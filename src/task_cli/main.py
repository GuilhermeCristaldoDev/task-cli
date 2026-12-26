import sys
import json
from pathlib import Path

from .Task import Task

TASKS_DIR = Path(__file__).resolve().parent / "tasks.json"

if not TASKS_DIR.is_file():
    inicial_state = {"last_id": 0, "tasks": {}}
    TASKS_DIR.write_text(
        json.dumps(inicial_state, ensure_ascii=False, indent=2), encoding="utf-8"
    )

def load_data() -> dict:
    return json.loads(TASKS_DIR.read_text(encoding="utf-8"))

def save_data(data: dict) -> None:
    TASKS_DIR.write_text(json.dumps(
        data, ensure_ascii=False, indent=2
    ), encoding="utf-8")
    

def cmd_add(args: list[str]) -> None:
    if not args:
        print("Erro: informe a descrição da tarefa! Ex: task-cli add 'ler 2 livros'")
        return

    description = " ".join(args).strip()
    if not description:
        print("Erro: a descrição não pode ser vazia")
        return

    data = load_data()

    data["last_id"] += 1
    task = Task(data["last_id"], description)

    data["tasks"][str(task.id)] = task.to_dict()
    save_data(data)

    print(f"Task adicionada com sucesso. (ID:{task.id})")

def cmd_delete(args: list[str]) -> None:
    if not args:
        print("Erro: informe o ID da tarefa")
        return

    task_id = args[0].strip()

    data = load_data()

    deleted = data["tasks"].pop(task_id, None)

    if not deleted:
        print("Essa tarefa não existe ou já foi deletada!")
        return

    save_data(data)

    print(f"Tarefa deletada com sucesso ({deleted['id']})")


COMMANDS = {
    "add": cmd_add,
    "delete": cmd_delete,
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
