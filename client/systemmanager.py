import json

class SystemManager:

    def __init__(self):
        with open("./system.json", "r") as f:
            self.config = json.load(f)

    def get_system_id(self, name: str) -> str:
        return self.config.get(name, "")

    def get_all_systems(self) -> dict:
        return self.config