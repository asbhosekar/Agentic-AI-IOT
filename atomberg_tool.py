
import requests
import os

# Toggle between real API and mock server
# Set USE_MOCK_SERVER=true to use local mock server
USE_MOCK_SERVER = os.getenv("USE_MOCK_SERVER", "false").lower() == "true"
BASE_URL = "http://localhost:5000" if USE_MOCK_SERVER else "https://api.developer.atomberg-iot.com"

class AtombergController:
    def __init__(self, token_manager):
        self.token_manager = token_manager

    def send_command(self, device_id, power=None, speed=None):
        access_token = self.token_manager.get_token()
        url = f"{BASE_URL}/v1/send_command"

        headers = {
            "accept": "application/json",
            "authorization": f"Bearer {access_token}",
            "x-api-key": self.token_manager.api_key,
            "content-type": "application/json"
        }

        command = {}
        if power is not None:
            command["power"] = bool(power)
        if speed is not None:
            command["speed"] = int(speed)

        payload = {"device_id": device_id, "command": command}
        print("SENDING:", payload)

        r = requests.post(url, json=payload, headers=headers)
        print("RESPONSE:", r.status_code, r.text)
        r.raise_for_status()
        return r.json()
