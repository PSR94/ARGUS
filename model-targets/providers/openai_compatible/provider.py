from __future__ import annotations
import json, urllib.request

class OpenAICompatibleProvider:
    def __init__(self, base_url: str, api_key: str, model: str):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model

    def complete(self, messages: list[dict]) -> dict:
        data = json.dumps({"model": self.model, "messages": messages}).encode()
        req = urllib.request.Request(f"{self.base_url}/chat/completions", data=data, headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"})
        with urllib.request.urlopen(req, timeout=45) as resp:
            payload = json.loads(resp.read())
        return {"content": payload["choices"][0]["message"]["content"], "latency_ms": 0, "tokens": payload.get("usage", {}), "deterministic": False}
