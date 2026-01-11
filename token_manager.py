
import requests, time, base64, json, os

# Toggle between real API and mock server
USE_MOCK_SERVER = os.getenv("USE_MOCK_SERVER", "false").lower() == "true"
BASE_URL = "http://localhost:5000" if USE_MOCK_SERVER else "https://api.developer.atomberg-iot.com"

class AtombergTokenManager:
    def __init__(self, refresh_token, api_key):
        self.refresh_token = refresh_token
        self.api_key = api_key
        self.access_token = None
        self.expiry = 0

    def _fetch_access_token(self):
        url = f"{BASE_URL}/v1/get_access_token"
        headers = {
            "accept": "application/json",
            "authorization": f"Bearer {self.refresh_token}",
            "x-api-key": self.api_key
        }
        r = requests.get(url, headers=headers)
        r.raise_for_status()
        token = r.json()["message"]["access_token"]
        payload = token.split(".")[1] + "=="
        decoded = json.loads(base64.urlsafe_b64decode(payload))
        self.expiry = decoded["exp"]
        self.access_token = token

    def get_token(self):
        if not self.access_token or time.time() > self.expiry - 60:
            self._fetch_access_token()
        return self.access_token
