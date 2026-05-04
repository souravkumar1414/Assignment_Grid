
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

personas = [
    {"id": "BotA", "text": "AI crypto Elon Musk optimist"},
    {"id": "BotB", "text": "Tech skeptic anti capitalism"},
    {"id": "BotC", "text": "Finance trading ROI mindset"},
]

persona_embeddings = [model.encode(p["text"]) for p in personas]
