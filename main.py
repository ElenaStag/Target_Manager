# main.py
from typing import List, Dict, Any
from storage import load_tasks, save_tasks
from tasks import add_task, list_tasks, complete_task, delete_task
from cli import print_header, print_menu, input_non_empty, input_int, confirm, render_tasks
from colorama import Fore

def main():
    tasks: List[Dict[str, Any]] = load_tasks()
    print_header()

    while True:
        print_menu()
        choice = input("Seleccione una opción: ").strip()

        try:
            if choice == "1":
                title = input_non_empty("Título: ")
                desc = input("Descripción (opcional): ").strip()
                task = add_task(tasks, title, desc)
                save_tasks(tasks)
                print(Fore.GREEN + f"Tarea creada con ID {task['id']}.")

            elif choice == "2":
                render_tasks(list_tasks(tasks))

            elif choice == "3":
                task_id = input_int("ID de la tarea a completar: ")
                updated = complete_task(tasks, task_id)
                save_tasks(tasks)
                print(Fore.GREEN + f"Tarea {updated['id']} marcada como completada.")

            elif choice == "4":
                task_id = input_int("ID de la tarea a eliminar: ")
                if confirm(f"¿Seguro que deseas eliminar la tarea {task_id}?"):
                    removed = delete_task(tasks, task_id)
                    save_tasks(tasks)
                    print(Fore.GREEN + f"Tarea {removed['id']} eliminada.")
                else:
                    print(Fore.YELLOW + "Acción cancelada.")

            elif choice == "0":
                print(Fore.CYAN + "Guardando y saliendo…")
                save_tasks(tasks)
                break

            else:
                print(Fore.YELLOW + "Opción no válida.")

        except (ValueError, KeyError) as e:
            print(Fore.RED + f"Error: {e}")

        except Exception as e:
            # Fallback: loguea en producción; aquí lo mostramos
            print(Fore.RED + f"Error inesperado: {e}")

if __name__ == "__main__":
    main()
