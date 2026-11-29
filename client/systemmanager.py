import json
import os
import requests

class SystemManager:

    def __init__(self):
        with open("./system.json", "r") as f:
            self.config = json.load(f)

    def get_system_id(self, name: str) -> str:
        return self.config.get(name, "")

    def get_all_systems(self) -> dict:
        return self.config

    def get_systems(self, token: str):
        url = os.getenv("BASE_URL") + f'/openapi/system'
        headers = {
                "Authorization": f"Bearer {token}"
            }
        response = requests.get(url, headers=headers)
        response.raise_for_status()
            
        return json.loads(response.json().get("data"))