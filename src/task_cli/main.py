import sys
import json
from pathlib import Path

from .Task import Task
from .StatusEnum import Status
from .utils import load_data, save_data, find_task_by_id, update_task

TASKS_DIR = Path(__file__).resolve().parent / "tasks.json"

if not TASKS_DIR.is_file():
    inicial_state = {"last_id": 0, "tasks": {}}
    TASKS_DIR.write_text(
        json.dumps(inicial_state, ensure_ascii=False, indent=2), encoding="utf-8"
    )    

def cmd_add(args: list[str]) -> None:
    if not args:
        print("Erro: informe a descrição da tarefa! Ex: task-cli add 'ler 2 livros'")
        return

    description = " ".join(args).strip()
    if not description:
        print("Erro: a descrição não pode ser vazia")
        return

    data = load_data(TASKS_DIR)

    data["last_id"] += 1
    task = Task(data["last_id"], description)

    data["tasks"][str(task.id)] = task.to_dict()
    save_data(TASKS_DIR, data)

    print(f"Task adicionada com sucesso. (ID:{task.id})")

def cmd_delete(args: list[str]) -> None:
    if not args:
        print("Erro: informe o ID da tarefa")
        return

    task_id = args[0].strip()

    data = load_data(TASKS_DIR)

    deleted = data["tasks"].pop(task_id, None)

    if not deleted:
        print("Essa tarefa não existe ou já foi deletada!")
        return

    save_data(TASKS_DIR, data)

    print(f"Tarefa deletada com sucesso ({deleted['id']})")

def cmd_list(args: list[str]):
    data = load_data(TASKS_DIR)
    tasks = [Task.from_dict(task) for task in data["tasks"].values()]

    if args:
        try: 
            status_filter = Status(args[0].lower())
        except ValueError:
            opcoes = ", ".join(s.value for s in Status)
            print(f"Status invalido: {args[0]}. Opções validas: {opcoes}")
            return

        tasks = [t for t in tasks if t.status == status_filter]

    if not tasks:
        print("Nenhuma task encontrada")
        return

    for task in tasks:
        print(task)

def cmd_mark_done(args: list[str]):
    if not args:
        print("Erro: informe o ID da tarefa!")
        return

    task_id = args[0].strip()

    task = find_task_by_id(TASKS_DIR, task_id)

    if not task:
            print(f"Task inexistente! (ID:{task_id})")
            return

    task_instance = Task.from_dict(task)

    task_instance.mark_done()

    data = update_task(TASKS_DIR, task_id, task_instance.to_dict())

    save_data(TASKS_DIR, data)

    print(f"Tarefa atualizada com sucesso! (ID:{task_id})")



COMMANDS = {
    "add": cmd_add,
    "delete": cmd_delete,
    "list": cmd_list,
    "mark-done": cmd_mark_done,
}
        
def main() -> None:
    args = sys.argv[1:]

    if not args:
        return

    command, *rest = args

    if command not in COMMANDS:
        print("Comandos disponiveis:")
        for command in COMMANDS:
            print(f"-{command}\n")
        return

    handler = COMMANDS[command]

    handler(rest)


if __name__ == "__main__":
    main()
