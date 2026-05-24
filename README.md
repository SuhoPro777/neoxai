# neoxai 🤖

Backend'da juda kuchli AI kutubxona - completion, embedding, klassifikatsiya va plugin tizimi.

## Kalit so'zlar
`ai`, `complete`, `embed`, `classify`, `summarize`, `plugin`, `backend`, `model`, `temperature`, `cache`

## O'rnatish
```bash
pip install https://github.com/SuhoPro777/neoxai.git
```

## Ishlatish

```python
from neoxai import NeoXAI

ai = NeoXAI(model="neonx-large", temperature=0.7)

result = ai.complete("Python'da ro'yxat qanday yaratiladi?")
print(result['completion'])

vector = ai.embed("Sun'iy intellekt")
print(f"Vektor o'lchami: {len(vector)}")

categories = ["texnologiya", "sport", "siyosat", "madaniyat"]
classified = ai.classify("Rossiyabot yangi AI modeli chiqardi", categories)
print(f"Kategoriya: {classified['label']} ({classified['confidence']:.2%})")

long_text = "Bu juda uzun matn bo'lib, uni qisqartirishimiz kerak. " * 20
short = ai.summarize(long_text, max_words=20)
print(f"Qisqartirma: {short}")

print(ai.stats())
```

## Real misol

```python
from neoxai import NeoXAI

ai = NeoXAI(temperature=0.8)

def translate_plugin(text, lang="uz"):
    return f"[{lang.upper()}] {text}"

ai.plugin("translate", translate_plugin)

questions = [
    "Neyron tarmoqlar nima?",
    "Deep learning qanday ishlaydi?",
    "Transformer arxitekturasi nima?",
]

for q in questions:
    r = ai.complete(q)
    translated = ai.use_plugin("translate", r['completion'], lang="en")
    print(f"Q: {q}")
    print(f"A: {r['completion'][:60]}...")
    print(f"EN: {translated[:60]}...\n")

print(f"Cache: {ai.stats()['cached']} ta")
```
