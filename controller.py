from memory import Memory

class Controller:
    def __init__(self, planner, executor):
        self.planner = planner
        self.executor = executor
        self.memory = Memory()


    def run(self, goal: str):
        print(f"\nGOAL: {goal}\n")

        steps = self.planner.create_plan(goal)

        print("PLAN:")
        for i, step in enumerate(steps, 1):
            print(f"{i}. {step}")

        print("\nEXECUTION:")
        for step in steps:
            result = self.executor.execute(step)
            self.memory.add(step, result)
            print(f"> {step} → {result}")

        print("\nMEMORY SUMMARY:")
        for item in self.memory.summary():
            print(f"- {item['step']}: {item['result']}")


