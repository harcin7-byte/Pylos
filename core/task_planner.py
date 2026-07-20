from core.task import Task
from core.task import TaskPlan

class TaskPlanner:
    def create(self, plan, data):
        task_plan = TaskPlan()
        task = Task(
            action=plan.action,
            data=data
        )
        task_plan.add_task(task)
        return task_plan