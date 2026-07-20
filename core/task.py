from dataclasses import dataclass, field
from typing import Any
import uuid


@dataclass
class Task:
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    action: str = ""
    data: Any = None
    status: str = "pending"
    result: Any = None
    error: str | None = None

    def complete(self, result):
        self.status = "completed"
        self.result = result
    def fail(self, error):
        self.status = "failed"
        self.error = str(error)

@dataclass
class TaskPlan:
    tasks: list[Task] = field(default_factory=list)
    def add_task(self, task: Task):
        self.tasks.append(task)
    def remove_task(self, task_id: str):
        self.tasks = [
            t for t in self.tasks
            if t.id != task_id
        ]
    def get_pending(self):
        return [
            t for t in self.tasks
            if t.status == "pending"
        ]
    def completed(self):
        return [
            t for t in self.tasks
            if t.status == "completed"
        ]
    def failed(self):
        return [
            t for t in self.tasks
            if t.status == "failed"
        ]
    def __iter__(self):
        return iter(self.tasks)