import requests
from mi_ia.memoria.memoria import cargar_memoria
from mi_ia.router.router import router

PUERTOS = {
    "turbo": 8080,
    "rapido": 8081,
    "general": 8082,
    "razonar": 8083
}

def responder(texto):
    memoria = cargar_memoria()

    modelo, texto_limpio = router(texto)
    puerto = PUERTOS[modelo]

    prompt = f"""
<|im_start|>system
{memoria}
Responde como chileno, directo y rápido.
<|im_end|>

<|im_start|>user
{texto_limpio}
<|im_end|>

<|im_start|>assistant
"""

    payload = {
        "prompt": prompt,
        "temperature": 0.4,
        "n_predict": 200,
        "stream": False
    }

    url = f"http://127.0.0.1:{puerto}/completion"

    try:
        r = requests.post(url, json=payload, timeout=20)
        data = r.json()
        return data.get("content", "").strip()
    except Exception as e:
        return f"[ERROR] Modelo '{modelo}' no respondió en puerto {puerto}: {e}"
