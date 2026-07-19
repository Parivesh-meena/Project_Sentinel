import json
from pathlib import Path


class Memory:
    """
    Handles Sentinel's long-term memory.
    """

    def __init__(self):
        self.memory_file = Path("memory/memory.json")
        self.memory = self.load()

    def load(self):

        if not self.memory_file.exists():
            return {}

        try:
            with open(self.memory_file, "r") as f:
                return json.load(f)
        except Exception:
            return {}

    def save(self):

        with open(self.memory_file, "w") as f:
            json.dump(self.memory, f, indent=4)

    def set(self, key, value):

        self.memory[key] = value
        self.save()

    def get(self, key):

        return self.memory.get(key)

    def delete(self, key):

        if key in self.memory:
            del self.memory[key]
            self.save()

    def show(self):

        return self.memory
