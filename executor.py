from shell_tools import run_shell

class Executor:
    def execute(self, step: str) -> str:
        step_lower = step.lower()

        if "list files" in step_lower:
            return run_shell("ls")

        if "show directory" in step_lower:
            return run_shell("pwd")

        return f"No executor rule for step: {step}"
