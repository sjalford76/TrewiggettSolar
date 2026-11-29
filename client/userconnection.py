
import json
import pprint

from dotenv import load_dotenv
import os
import requests
from client.systemmanager import SystemManager

class UserPasswordConnection:
    def __init__(self):
        self.user_name = os.getenv("SIGEN_USERNAME")
        self.password = os.getenv("SIGEN_PASSWORD")

        self.token = self._get_token()

    def _get_token(self) -> str:
        body = {
            "username": self.user_name,
            "password": self.password
        }

        url = os.getenv("BASE_URL") + '/openapi/auth/login/password'
        
        response = requests.post(url, json=body)
        response.raise_for_status()
        
        data = json.loads(response.json().get("data"))
                      
        return data.get("accessToken")

   

def main():
    load_dotenv()
    connection = UserPasswordConnection()
    system_manager = SystemManager()
    systems = system_manager.get_systems(connection.token)
    pprint.pprint(systems)
    with open("system.json", "w") as f:
        system = {system.get("systemName")[7:]: system.get("systemId") for system in systems}
        json.dump(system, f)

    
if __name__ == "__main__":
    main()