
import os
import json
import requests
from dotenv import load_dotenv
import pprint

import base64

class KeyConnection:
    def __init__(self):
        self.api_key = os.getenv("SIGEN_API_KEY")
        self.api_secret = os.getenv("SIGEN_API_SECRET")
        if not self.api_key or not self.api_secret:
            raise ValueError("Missing SIGEN_API_KEY or SIGEN_API_SECRET in .env")
        self.key = base64.b64encode(f"{self.api_key}:{self.api_secret}".encode()).decode()

    def get_token(self):
        url = os.getenv("BASE_URL") + f'/openapi/auth/login/key'
        response = requests.post(url, json={"key": self.key})
        response.raise_for_status()
        
        data = response.json()
        
        # Handle both string and dict formats for 'data' field
        inner_data = data.get("data")
        if isinstance(inner_data, str):
            inner_data = json.loads(inner_data)
        
        token = inner_data.get("accessToken")
        
        if not token:
            raise ValueError(f"Could not extract accessToken from response: {data}")
        
        return token

if __name__ == "__main__":
    load_dotenv()
    connection = KeyConnection()
    token = connection.get_token()

    from client.systemmanager import SystemManager
    system_manager = SystemManager()
    systems = system_manager.get_systems(token)

    for s in systems:
        pprint.pprint(s)
    
    