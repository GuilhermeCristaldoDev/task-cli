from datetime import datetime

from .StatusEnum import Status

class Task:
    def __init__(self,id: int, description: str):
        self.id = id
        self.description = description
        self.status = Status.TODO
        self.createdAt = datetime.now().isoformat(timespec="seconds")
        self.updatedAt = None

    def mark_in_progress(self):
        self.status = Status.IN_PROGRESS
        self.updatedAt = datetime.now().isoformat(timespec="seconds")

    def mark_done(self):
        self.status = Status.DONE
        self.updatedAt = datetime.now().isoformat(timespec="seconds")

    def __str__(self):
        return f"[{"x" if self.status == Status.DONE else ""}] {self.id}: {self.description if self.description else ""}"
    
    
    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt
        }