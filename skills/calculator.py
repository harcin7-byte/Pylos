from skills.base import BaseSkill


class CalculatorSkill(BaseSkill):

    def name(self):
        return "calculator"

    def execute(self, expression):
        try:
            result = eval(expression)
            return str(result)
        except Exception:
            return "Invalid mathematical expression."