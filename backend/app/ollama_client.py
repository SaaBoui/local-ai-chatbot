import requests


OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:1.5b"


def generate_reply(user_message: str) -> str:
    """
    Sends a user message to a local Ollama model and returns the generated text.
    """
    payload = {
        "model": MODEL_NAME,
        "prompt": (
            "You are a helpful, concise assistant. "
            "Answer clearly and professionally.\n\n"
            f"User: {user_message}\n"
            "Assistant:"
        ),
        "stream": False,
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=120)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise RuntimeError(f"Could not connect to Ollama: {exc}") from exc

    data = response.json()
    return data.get("response", "").strip()