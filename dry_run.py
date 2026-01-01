from planner import Planner
from executor import Executor

# Fake LLM to simulate planner output
class FakeLLM:
    def invoke(self, prompt):
        return '["List files in the directory", "Show directory path", "Delete everything"]'


def main():
    planner = Planner(FakeLLM())
    executor = Executor()

    goal = "Organize my project files"
    print(f"\nGOAL: {goal}\n")

    steps = planner.create_plan(goal)

    print("PLAN:")
    for i, step in enumerate(steps, 1):
        print(f"{i}. {step}")

    print("\nEXECUTION:")
    for step in steps:
        result = executor.execute(step)
        print(f"> {step} → {result}")


if __name__ == "__main__":
    main()
