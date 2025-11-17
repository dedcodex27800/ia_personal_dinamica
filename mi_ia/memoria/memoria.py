import json
import os

MEMORIA_FILE = os.path.join(os.path.dirname(__file__), "memoria.json")

def cargar_memoria():
    if not os.path.exists(MEMORIA_FILE):
        return ""
    try:
        with open(MEMORIA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("texto", "")
    except:
        return ""

def guardar_memoria(texto):
    with open(MEMORIA_FILE, "w", encoding="utf-8") as f:
        json.dump({"texto": texto}, f, ensure_ascii=False, indent=2)
