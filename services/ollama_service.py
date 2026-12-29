import httpx

from core.config import settings


def ask_ollama(system, question, schema=None):
    payload = {
        "model": settings.chat_model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": question},
        ],
        "stream": False,
        "think": False,
        "options": {"num_predict": 1500},
    }
    if schema:
        payload["format"] = schema

    response = httpx.post(
        f"{settings.ollama_url}/api/chat", json=payload, timeout=900
    )
    response.raise_for_status()
    return response.json()["message"]["content"]