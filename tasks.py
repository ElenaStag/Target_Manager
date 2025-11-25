# tasks.py
from datetime import datetime
from typing import List, Dict, Any, Optional

def _next_id(tasks: List[Dict[str, Any]]) -> int:
    return (max((t["id"] for t in tasks), default=0) + 1)

def validate_title(title: str) -> str:
    title = title.strip()
    if not title:
        raise ValueError("El título es obligatorio y no puede estar vacío.")
    if len(title) > 120:
        raise ValueError("El título no puede exceder 120 caracteres.")
    return title

def add_task(tasks: List[Dict[str, Any]], title: str, description: Optional[str] = None) -> Dict[str, Any]:
    title = validate_title(title)
    now = datetime.now().isoformat(timespec="seconds")
    task: Dict[str, Any] = {
        "id": _next_id(tasks),
        "titulo": title,
        "descripcion": (description or "").strip(),
        "completada": False,
        "creada_en": now,
        "completada_en": None,
    }
    tasks.append(task)
    return task

def list_tasks(tasks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Return a copy of the tasks list to prevent accidental modifications.
    
    Args:
        tasks: A list of dictionaries containing task information.
    
    Returns:
        A shallow copy of the input tasks list.
    """
    # Devuelve copia para evitar modificaciones accidentales
    return list(tasks)

def complete_task(tasks: List[Dict[str, Any]], task_id: int) -> Dict[str, Any]:
    for t in tasks:
        if t["id"] == task_id:
            if t["completada"]:
                raise ValueError(f"La tarea {task_id} ya estaba completada.")
            t["completada"] = True
            t["completada_en"] = datetime.now().isoformat(timespec="seconds")
            return t
    raise KeyError(f"No se encontró la tarea con ID {task_id}.")

def delete_task(tasks: List[Dict[str, Any]], task_id: int) -> Dict[str, Any]:
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            return tasks.pop(i)
    raise KeyError(f"No se encontró la tarea con ID {task_id}.")
