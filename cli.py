# cli.py
from typing import List, Dict, Any
from colorama import init, Fore, Style

init(autoreset=True)

def print_header():
    print(Style.BRIGHT + Fore.CYAN + "=== Gestor de Tareas ===" + Style.RESET_ALL)

def print_menu():
    print("\nAcciones:")
    print("  1) Agregar tarea")
    print("  2) Listar tareas")
    print("  3) Marcar como completada")
    print("  4) Eliminar tarea")
    print("  0) Salir")

def input_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(Fore.YELLOW + "El valor no puede estar vacío.")

def input_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        if raw.isdigit():
            return int(raw)
        print(Fore.YELLOW + "Ingrese un número válido.")

def confirm(prompt: str) -> bool:
    ans = input(prompt + " [s/N]: ").strip().lower()
    return ans in ("s", "si", "y", "yes")

def render_tasks(tasks: List[Dict[str, Any]]) -> None:
    if not tasks:
        print(Fore.YELLOW + "No hay tareas aún.")
        return
    print("\n" + Style.BRIGHT + "Tareas:" + Style.RESET_ALL)
    for t in tasks:
        color = Fore.GREEN if t["completada"] else Fore.RED
        status = "✔ Completada" if t["completada"] else "⏳ Pendiente"
        print(
            f"{color}[{t['id']}] {t['titulo']} - {status}{Style.RESET_ALL}"
        )
        if t["descripcion"]:
            print("    " + Fore.WHITE + t["descripcion"])
        print(
            "    creada: " + Fore.BLUE + t["creada_en"] +
            ((" | completada: " + Fore.GREEN + t["completada_en"]) if t["completada"] else "")
        )
