# storage.py
import json
from pathlib import Path
from typing import List, Dict, Any

DATA_PATH = Path(__file__).parent / "tasks.json"

def load_tasks() -> List[Dict[str, Any]]:
    if not DATA_PATH.exists():
        return []
    try:
        with DATA_PATH.open("r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data  # type: ignore[return-value]
            return []
    except json.JSONDecodeError:
        # Archivo corrupto: haz backup y empieza limpio
        backup = DATA_PATH.with_suffix(".bak.json")
        DATA_PATH.rename(backup)
        return []

def save_tasks(tasks: List[Dict[str, Any]]) -> None:
    # Escribe de forma atómica para evitar corrupción si el proceso se interrumpe
    tmp_path = DATA_PATH.with_suffix(".tmp.json")
    with tmp_path.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)
    tmp_path.replace(DATA_PATH)
