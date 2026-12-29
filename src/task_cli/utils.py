import json

from .Task import Task

def load_data(file: str) -> dict:
    return json.loads(file.read_text(encoding="utf-8"))

def save_data(file: str, data: dict) -> None:
    file.write_text(json.dumps(
        data, ensure_ascii=False, indent=2
    ), encoding="utf-8")

def find_task_by_id(file: str, task_id: str) -> Task | None:
    data = load_data(file)

    task = data["tasks"].get(task_id, None)

    if task:
        return task
    return None

def update_task(file: str, task_id: str, data_to_update: dict):
    data = load_data(file)

    data["tasks"][task_id] = data_to_update

    return data