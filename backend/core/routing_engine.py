
from sentence_transformers import util
from backend.core.persona_index import model, personas, persona_embeddings

def route_post_to_bots(post_content: str, threshold: float = 0.75):
    post_vec = model.encode(post_content)
    results = []

    for i, p_vec in enumerate(persona_embeddings):
        score = util.cos_sim(post_vec, p_vec).item()
        if score >= threshold:
            results.append({
                "bot_id": personas[i]["id"],
                "similarity": round(score, 3)
            })

    return results
