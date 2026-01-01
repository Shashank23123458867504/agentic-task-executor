import json
from pathlib import Path


class Memory:
    def __init__(self, file_path="data/memory.json"):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(exist_ok=True)

        if self.file_path.exists():
            with open(self.file_path, "r") as f:
                self.data = json.load(f)
        else:
            self.data = {"history": []}

    def add(self, step: str, result: str):
        entry = {
            "step": step,
            "result": result
        }
        self.data["history"].append(entry)
        self._save()

    def _save(self):
        with open(self.file_path, "w") as f:
            json.dump(self.data, f, indent=2)

    def summary(self):
        return self.data["history"]
