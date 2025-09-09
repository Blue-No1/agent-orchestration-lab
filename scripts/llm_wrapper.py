# Swappable wrapper; later point to local OpenAI-compatible endpoint
import requests, os

API_BASE = os.getenv("API_BASE", "http://localhost:8000/v1")
API_KEY = os.getenv("API_KEY", "dummy")

def complete(prompt):
    try:
        r = requests.post(f"{API_BASE}/completions", json={
          "model": "meta-llama/Llama-3-8B-Instruct",
          "prompt": prompt,
          "max_tokens": 64
        }, headers={"Authorization": f"Bearer {API_KEY}"})
        return r.json().get("choices",[{}])[0].get("text","")
    except Exception as e:
        return f"[llm error] {e}"
