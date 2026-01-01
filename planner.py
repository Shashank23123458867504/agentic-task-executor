import json

class Planner:
    def __init__(self, llm):
        self.llm = llm

    def create_plan(self, goal: str):
        if not goal or not isinstance(goal, str):
            raise ValueError("Goal must be a non-empty string")

        prompt = f"""
Break the following goal into clear, ordered, executable steps.
Rules:
- Return ONLY a JSON list
- No explanations

Goal:
{goal}
"""

        response = self.llm.invoke(prompt)

        try:
            steps = json.loads(response)
            if not isinstance(steps, list):
                raise ValueError("Planner output is not a list")
            return steps
        except Exception as e:
            raise RuntimeError(f"Planner failed: {e}")
