from core.task_planner import TaskPlanner

class Router:
    def __init__(self, planner, executor):
        self.planner = planner
        self.executor = executor
        self.task_planner = TaskPlanner()

    def route(self, command, data):
        plan = self.planner.create_plan(command)
        task_plan = self.task_planner.create(
            plan,
            data
        )
        return self.executor.execute(task_plan)