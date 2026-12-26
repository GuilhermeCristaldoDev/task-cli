import sys
import json
from pathlib import Path

from .Task import Task

TASKS_DIR = Path(__file__).resolve().parent / "tasks.json"

if not TASKS_DIR.is_file():
    inicial_state = {"last_id": 0, "tasks": []}
    TASKS_DIR.write_text(
        json.dumps(inicial_state, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    

def cmd_add(args: list[str]):
    if not args:
        print("Erro: informe a descrição da tarefa! Ex: task-cli add 'ler 2 livros'")
        return

    description = "".join(args).strip()
    if not description:
        print("Erro: a descrição não pode ser vazia")
        return

    data = json.loads(TASKS_DIR.read_text(encoding="utf-8"))

    data["last_id"] += 1
    task = Task(data["last_id"], description)

    data["tasks"].append(task.to_dict())
    TASKS_DIR.write_text(json.dumps(
        data, ensure_ascii=False, indent=2
    ), encoding="utf-8")

    print(f"Task adicionada com sucesso. (ID:{task.id})")

COMMANDS = {
    "add": cmd_add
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
