import os
import requests
import json 
from dotenv import load_dotenv
from client.userconnection import UserPasswordConnection
from client.systemmanager import SystemManager
import datetime

def get_energy_flow(system_id: str, token: str) -> dict:
    url = os.getenv("BASE_URL") + f"/openapi/systems/{system_id}/energyFlow"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    ts = datetime.datetime.fromtimestamp(response.json().get("timestamp"))
    print("Timestamp:", ts)
    data = json.loads(response.json().get("data"))

    power = dict(
        system_id = system_id,
        timestamp = ts,
        pvFlow = data.get("pvPower"),
        gridPower = data.get("gridPower"),
        loadPower = data.get("loadPower")
    )
    print("Energy Flow Data:", power)
    return power


if __name__ == "__main__":
    load_dotenv()

    system_manager = SystemManager()
    system_id = system_manager.get_system_id("Stables")

    connection = UserPasswordConnection()

    response = get_energy_flow(system_id, connection.token)
    print(response)




