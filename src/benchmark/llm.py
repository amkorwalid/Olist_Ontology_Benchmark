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


class OutOfQuota(RuntimeError):
    """The provider keeps refusing requests; resume the run later."""


class LLM:
    def __init__(self, provider, model):
        if provider not in PROVIDERS:
            raise SystemExit(f"unknown provider {provider!r}: choose one of {', '.join(PROVIDERS)}")
        key = os.getenv(f"{provider.upper()}_API_KEY")
        if not key:
            raise SystemExit(f"set {provider.upper()}_API_KEY in .env")
        self.url, self.model = PROVIDERS[provider], model
        self.headers = {"Authorization": f"Bearer {key}"}
        self.temperature = float(os.getenv("LLM_TEMPERATURE") or 0)

    def models(self):
        response = requests.get(f"{self.url}/models", headers=self.headers, timeout=60)
        if not response.ok:
            raise SystemExit(f"{response.status_code} {response.text[:300]}")
        return sorted(m["id"] for m in response.json()["data"])

    def ask(self, messages):
        """Return (text, input tokens, output tokens, seconds), waiting out rate limits."""
        body = {"model": self.model, "messages": messages, "temperature": self.temperature}
        for attempt in range(6):
            started = time.time()
            response = requests.post(f"{self.url}/chat/completions", headers=self.headers, json=body, timeout=300)
            if response.status_code == 429 or response.status_code >= 500:
                try:
                    wait = float(response.headers["retry-after"])
                except (KeyError, ValueError):
                    wait = 5 * 2 ** attempt
                if wait > 120:
                    break
                log.info("HTTP %s, waiting %.0fs", response.status_code, wait)
                time.sleep(wait)
                continue
            if not response.ok:
                raise SystemExit(f"{response.status_code} {response.text[:500]}")
            data = response.json()
            usage = data.get("usage") or {}
            tokens_in = usage.get("prompt_tokens", 0)
            # total - prompt also counts the hidden "thinking" tokens that some providers bill as output
            tokens_out = usage.get("total_tokens", 0) - tokens_in
            return data["choices"][0]["message"].get("content") or "", tokens_in, tokens_out, time.time() - started
        raise OutOfQuota(f"HTTP {response.status_code} {response.text[:300]}")
