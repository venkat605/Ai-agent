import httpx
from core.config import settings


def embed(texts):
    payload={"model":settings.embed_model,"input":texts}
    response=httpx.post(
        f"{settings.ollama_url}/api/embed",json=payload,timeout=300
    )
    response.raise_for_status()
    return response.json()["embeddings"]