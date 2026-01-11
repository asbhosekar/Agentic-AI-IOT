
from typing import Optional
from langchain.tools import tool
from token_manager import AtombergTokenManager
from atomberg_tool import AtombergController

REFRESH_TOKEN = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJ1c2VybmFtZSI6Imdvb2dsZV8xMTEyOTA3NDA0MDM5NzUyMzE3MjUiLCJ0eXBlIjoicmVmcmVzaCIsImlzcyI6ImRldmVsb3Blci5hdG9tYmVyZy1pb3QuY29tIiwiZGV2ZWxvcGVyX2lkIjoiM1dVcVV0UVBlaSIsImp0aSI6ImFlMDlkZTdiLWY3ZWItNGYxMS05MzlhLTM4MWI5MmViYzRjNiIsImlhdCI6MTc2NzAzOTgxMywiZXhwIjoyMDgyMzk5ODEzfQ.rk5G5vn95vd88KS9AynbwN_q4FLWJAWYNzqYHYEyWrk"
API_KEY = "N2rlie9mS8gLlUTRHrp8Zx10yZiMVLjYUNUKFD6a"

token_mgr = AtombergTokenManager(REFRESH_TOKEN, API_KEY)
controller = AtombergController(token_mgr)

@tool
def control_atomberg_device(device_id: str, power: Optional[bool]=None, speed: Optional[int]=None):
     """
     Control an Atomberg IoT device.

     Args:
        device_id: Unique Atomberg device ID
        power: true to turn ON, false to turn OFF (optional)
        speed: Fan speed level as integer (optional)

      The tool composes the correct Atomberg payload automatically.
      """
     return controller.send_command(device_id, power, speed)
