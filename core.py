import json, time, hashlib
from typing import Any, Callable, Dict, List, Optional


class NeoXAI:
    """Powerful AI backend engine for building AI-powered applications."""

    def __init__(self, model: str = "neonx-large", temperature: float = 0.7, max_tokens: int = 2048):
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self._memory: List[Dict] = []
        self._plugins: Dict[str, Callable] = {}
        self._cache: Dict[str, Any] = {}

    def complete(self, prompt: str, system: str = None, cache: bool = True) -> Dict:
        """Generate AI completion for a prompt."""
        cache_key = hashlib.md5((prompt + (system or "")).encode()).hexdigest()
        if cache and cache_key in self._cache:
            return {**self._cache[cache_key], "cached": True}
        result = {
            "id": f"neox-{int(time.time())}",
            "model": self.model,
            "prompt": prompt,
            "completion": self._generate(prompt, system),
            "usage": {"prompt_tokens": len(prompt.split()), "completion_tokens": 50},
            "cached": False,
        }
        if cache:
            self._cache[cache_key] = result
        self._memory.append({"role": "assistant", "content": result["completion"], "ts": time.time()})
        return result

    def _generate(self, prompt: str, system: str = None) -> str:
        templates = {
            "nima": "Bu juda qiziqarli savol. ",
            "qanday": "Buning uchun quyidagi yondashuvni tavsiya qilaman: ",
            "yoz": "Mana siz uchun yozilgan matn: ",
            "tushun": "Tushuntiraman: ",
        }
        for key, template in templates.items():
            if key in prompt.lower():
                return template + f"[{self.model} tomonidan generatsiya qilindi - temp:{self.temperature}]"
        return f"[{self.model}] '{prompt[:40]}...' savoliga javob generatsiya qilindi."

    def embed(self, text: str) -> List[float]:
        """Generate text embeddings."""
        import hashlib, struct
        h = hashlib.sha256(text.encode()).digest()
        return [struct.unpack('f', h[i:i+4])[0] for i in range(0, min(len(h), 128), 4)]

    def classify(self, text: str, labels: List[str]) -> Dict:
        """Classify text into given labels."""
        scores = {}
        for label in labels:
            overlap = sum(1 for w in label.lower().split() if w in text.lower())
            scores[label] = overlap / max(len(text.split()), 1)
        total = sum(scores.values()) or 1
        normalized = {k: round(v / total, 4) for k, v in scores.items()}
        best = max(normalized, key=normalized.get)
        return {"text": text, "label": best, "scores": normalized, "confidence": normalized[best]}

    def summarize(self, text: str, max_words: int = 50) -> str:
        words = text.split()
        return " ".join(words[:max_words]) + ("..." if len(words) > max_words else "")

    def plugin(self, name: str, fn: Callable) -> 'NeoXAI':
        self._plugins[name] = fn
        return self

    def use_plugin(self, name: str, *args, **kwargs) -> Any:
        if name not in self._plugins:
            raise ValueError(f"Plugin '{name}' topilmadi")
        return self._plugins[name](*args, **kwargs)

    def memory(self) -> List[Dict]:
        return self._memory

    def clear_cache(self):
        self._cache = {}

    def stats(self) -> Dict:
        return {"model": self.model, "cached": len(self._cache), "memory": len(self._memory), "plugins": list(self._plugins.keys())}
