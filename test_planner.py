from planner import Planner

class FakeLLM:
    def invoke(self, prompt):
        return '["List files", "Read files", "Generate summary"]'

planner = Planner(FakeLLM())
steps = planner.create_plan("Organize my project")
print(steps)
