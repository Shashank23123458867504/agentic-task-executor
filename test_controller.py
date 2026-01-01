from controller import Controller
from planner import Planner
from executor import Executor


class FakeLLM:
    def invoke(self, prompt):
        return '["List files in the directory", "Show directory path", "Delete everything"]'


planner = Planner(FakeLLM())
executor = Executor()
controller = Controller(planner, executor)

controller.run("Organize my project files")
