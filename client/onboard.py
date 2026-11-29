from client.keyconnection import KeyConnection
from client.systemmanager import SystemManager
import json
import os
import requests
from dotenv import load_dotenv
import pprint


def onboard(token, systems):
    url = os.getenv("BASE_URL") + "/openapi/board/onboard"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    response = requests.post(url, json=systems, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    load_dotenv()
    connection = KeyConnection()
    token = connection.get_token()

    system_manager = SystemManager()
    systems = list(['DQDPD1793788303','LVPXV1793721978'])#system_manager.get_all_systems().values())

    print("Onboarding systems...")
    print("Systems to onboard:", systems)
    pprint.pprint(onboard(token, systems))

