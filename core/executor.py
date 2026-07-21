"""
Pylos Executor

Executes the plan using registered skills.
"""
from core.planner import Plan 
from core.logger import log_skill

class Executor:

    def __init__(self, registry):
        self.registry = registry

    def execute(self, task_plan):
        results = []

        for task in task_plan:
            skill = self.registry.get(task.action)
            log_skill(skill.name())
            if skill is None:
                task.fail(
                    f"{task.action} not registered."
                )
                results.append(task)
                continue

            try:
                output = skill.execute(task.data)
                task.complete(output)
            except Exception as e:
                task.fail(e)
            results.append(task)
            
        if len(results) == 1:
            if results[0].status == "completed":
                return results[0].result
            return results[0].error
        return results