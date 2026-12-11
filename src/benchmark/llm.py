"""One client for every provider: they all accept the OpenAI chat-completions format."""
import logging
import os
import time

import requests

log = logging.getLogger("benchmark.llm")

PROVIDERS = {
    "gemini": "https://generativelanguage.googleapis.com/v1beta/openai",
    "groq": "https://api.groq.com/openai/v1",
    "deepseek": "https://api.deepseek.com",
    "openai": "https://api.openai.com/v1",
}
# These reject any temperature but their default (1), so LLM_TEMPERATURE is not sent to them.
DEFAULT_TEMPERATURE_ONLY = {"gpt-6-luna"}


class ProviderError(RuntimeError):
    """This provider or model cannot be used; the other models can still run."""


class OutOfQuota(ProviderError):
    """The provider keeps refusing requests; resume the run later."""


class LLM:
    def __init__(self, provider, model):
        if provider not in PROVIDERS:
            raise ProviderError(f"unknown provider {provider!r}: choose one of {', '.join(PROVIDERS)}")
        key = os.getenv(f"{provider.upper()}_API_KEY")
        if not key:
            raise ProviderError(f"set {provider.upper()}_API_KEY in .env")
        self.url, self.model = PROVIDERS[provider], model
        self.headers = {"Authorization": f"Bearer {key}"}
        self.temperature = None if model in DEFAULT_TEMPERATURE_ONLY else float(os.getenv("LLM_TEMPERATURE") or 0)

    def models(self):
        response = requests.get(f"{self.url}/models", headers=self.headers, timeout=60)
        if not response.ok:
            raise ProviderError(f"HTTP {response.status_code} {response.text[:300]}")
        return sorted(m["id"] for m in response.json()["data"])

    def ask(self, messages):
        """Return (text, input tokens, output tokens, seconds), waiting out rate limits and outages."""
        body = {"model": self.model, "messages": messages}
        if self.temperature is not None:
            body["temperature"] = self.temperature
        for attempt in range(6):
            started = time.time()
            wait = 5 * 2 ** attempt
            try:
                response = requests.post(f"{self.url}/chat/completions", headers=self.headers, json=body, timeout=300)
            except requests.RequestException as error:
                problem = str(error)[:300]
            else:
                problem = f"HTTP {response.status_code} {response.text[:300]}"
                if response.status_code == 429 or response.status_code >= 500:
                    try:
                        wait = float(response.headers["retry-after"])
                    except (KeyError, ValueError):
                        pass
                elif not response.ok:
                    raise ProviderError(problem)
                else:
                    try:
                        data = response.json()
                    except ValueError:
                        data = None
                    if isinstance(data, dict) and data.get("choices"):  # a 200 reply can still be empty or null
                        break
            if wait > 120 or attempt == 5:
                raise OutOfQuota(problem)
            log.info("%s: waiting %.0fs", problem[:80], wait)
            time.sleep(wait)
        usage = data.get("usage") or {}
        tokens_in = usage.get("prompt_tokens", 0)
        # total - prompt also counts the hidden "thinking" tokens that some providers bill as output
        tokens_out = usage.get("total_tokens", 0) - tokens_in
        return data["choices"][0]["message"].get("content") or "", tokens_in, tokens_out, time.time() - started
