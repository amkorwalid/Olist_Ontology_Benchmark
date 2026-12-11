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
    "openrouter": "https://openrouter.ai/api/v1",
}
# These reject any temperature but their default (1), so LLM_TEMPERATURE is not sent to them.
DEFAULT_TEMPERATURE_ONLY = {"gpt-6-luna"}
# OpenRouter serves a model from several hosts at different precisions, so each model stays on one:
# the fullest precision on offer.
OPENROUTER_MAX_TOKENS = 8000  # a model that loops would otherwise write for half an hour
OPENROUTER_HOSTS = {
    "mistralai/ministral-3b-2512": "mistral/zdr",
    "mistralai/ministral-8b-2512": "mistral/zdr",
    "mistralai/ministral-14b-2512": "mistral/zdr",
    "google/gemma-3-4b-it": "deepinfra/bf16",
    "google/gemma-3-12b-it": "deepinfra/bf16",
    "google/gemma-4-26b-a4b-it": "coreweave/bf16",
    "meta-llama/llama-3.2-3b-instruct": "parasail/bf16",
    "meta-llama/llama-3.1-8b-instruct": "coreweave/bf16",
    "qwen/qwen3.5-9b": "deepinfra/bf16",
    "qwen/qwen3-14b": "deepinfra/fp8",
    "openai/gpt-oss-20b": "deepinfra/bf16",
}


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
        host = OPENROUTER_HOSTS.get(model) if provider == "openrouter" else None
        self.extra = {"provider": {"only": [host], "allow_fallbacks": False}} if host else {}
        if provider == "openrouter":
            self.extra["max_tokens"] = OPENROUTER_MAX_TOKENS
        self.temperature = None if model in DEFAULT_TEMPERATURE_ONLY else float(os.getenv("LLM_TEMPERATURE") or 0)

    def models(self):
        response = requests.get(f"{self.url}/models", headers=self.headers, timeout=60)
        if not response.ok:
            raise ProviderError(f"HTTP {response.status_code} {response.text[:300]}")
        return sorted(m["id"] for m in response.json()["data"])

    def ask(self, messages):
        """Return (text, input tokens, output tokens, seconds), waiting out rate limits and outages."""
        body = {"model": self.model, "messages": messages, **self.extra}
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
