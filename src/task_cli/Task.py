from datetime import datetime

from .StatusEnum import Status

class Task:
    def __init__(
            self,
            id: int, 
            description: str,
            status: Status = Status.TODO,
            createdAt: str | None = None,
            updatedAt: str | None = None
            ):
        self.id = id
        self.description = description
        self.status = Status(status)
        self.createdAt = createdAt or datetime.now().isoformat(timespec="seconds")
        self.updatedAt = updatedAt

    def mark_in_progress(self):
        self.status = Status.IN_PROGRESS
        self.updatedAt = datetime.now().isoformat(timespec="seconds")

    def mark_done(self):
        self.status = Status.DONE
        self.updatedAt = datetime.now().isoformat(timespec="seconds")

    def __str__(self):
        return f"[{self.status_to_string()}] {self.id}: {self.description if self.description else ""}"
    
    def status_to_string(self) -> str:
        match self.status:
            case Status.DONE:
                return "x"
            case Status.IN_PROGRESS:
                return "-"
            case Status.TODO:
                return ""
    
    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "createdAt": self.createdAt,
            "updatedAt": self.updatedAt
        }


    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            id=data["id"],
            description=data["description"],
            status=data["status"],
            createdAt=data["createdAt"],
            updatedAt=data.get("updatedAt")
        )

    