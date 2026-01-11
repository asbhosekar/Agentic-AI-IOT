# 🧪 Postman Testing Guide - Atomberg IoT Mock API

This guide helps you test the Mock Atomberg IoT Server using Postman.

---

## 📋 Prerequisites

1. **Postman** installed ([Download here](https://www.postman.com/downloads/))
2. **Python** with dependencies installed
3. **Mock server** running

---

## 🚀 Step 1: Start the Mock Server

```bash
# Navigate to project folder
cd Atomberg_Agentic_AI_IoT_Demo

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Start mock server
python mock_server.py
```

You should see:
```
============================================================
🏠 MOCK ATOMBERG IoT SERVER
============================================================

📱 Available Devices:
   • 3c84275783dc: Living Room Fan (Power: OFF, Speed: 0)
   • fan001: Bedroom Fan (Power: OFF, Speed: 0)
   • fan002: Kitchen Fan (Power: ON, Speed: 2)

🌐 Server running at: http://localhost:5000
============================================================
```

---

## 📱 Available Device IDs

| Device ID | Name | Initial State |
|-----------|------|---------------|
| `3c84275783dc` | Living Room Fan | OFF, Speed 0 |
| `fan001` | Bedroom Fan | OFF, Speed 0 |
| `fan002` | Kitchen Fan | ON, Speed 2 |

---

## 🔗 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome page with docs |
| GET | `/v1/list_devices` | List all devices |
| GET | `/v1/get_access_token` | Get authentication token |
| GET | `/v1/get_device_state?device_id=XXX` | Get device status |
| POST | `/v1/send_command` | Send command to device |

---

## 🧪 Postman Tests

### Test 1: Welcome Page (Browser)

Open browser and go to: `http://localhost:5000`

---

### Test 2: List All Devices

| Setting | Value |
|---------|-------|
| **Method** | `GET` |
| **URL** | `http://localhost:5000/v1/list_devices` |

**Expected Response:**
```json
{
    "status": "Success",
    "devices": [
        {"device_id": "3c84275783dc", "name": "Living Room Fan", "power": false, "speed": 0, "online": true},
        {"device_id": "fan001", "name": "Bedroom Fan", "power": false, "speed": 0, "online": true},
        {"device_id": "fan002", "name": "Kitchen Fan", "power": true, "speed": 2, "online": true}
    ]
}
```

---

### Test 3: Get Access Token

| Setting | Value |
|---------|-------|
| **Method** | `GET` |
| **URL** | `http://localhost:5000/v1/get_access_token` |

**Expected Response:**
```json
{
    "status": "Success",
    "message": {
        "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
    }
}
```

---

### Test 4: Get Device State

| Setting | Value |
|---------|-------|
| **Method** | `GET` |
| **URL** | `http://localhost:5000/v1/get_device_state?device_id=fan001` |

**Expected Response:**
```json
{
    "status": "Success",
    "device": {
        "device_id": "fan001",
        "name": "Bedroom Fan",
        "power": false,
        "speed": 0,
        "online": true
    }
}
```

---

### Test 5: Turn ON Fan (POST) ⭐

| Setting | Value |
|---------|-------|
| **Method** | `POST` |
| **URL** | `http://localhost:5000/v1/send_command` |

**Headers:**
| Key | Value |
|-----|-------|
| Content-Type | application/json |

**Body (raw JSON):**
```json
{
    "device_id": "fan001",
    "command": {
        "power": true,
        "speed": 3
    }
}
```

**Expected Response:**
```json
{
    "status": "Success",
    "message": "Command executed successfully",
    "device_state": {
        "device_id": "fan001",
        "name": "Bedroom Fan",
        "power": true,
        "speed": 3
    }
}
```

---

### Test 6: Turn OFF Fan

**Body:**
```json
{
    "device_id": "fan001",
    "command": {
        "power": false
    }
}
```

---

### Test 7: Change Speed Only

**Body:**
```json
{
    "device_id": "3c84275783dc",
    "command": {
        "speed": 5
    }
}
```

---

### Test 8: Invalid Device (Error Case)

**Body:**
```json
{
    "device_id": "invalid_device",
    "command": {
        "power": true
    }
}
```

**Expected Response (404):**
```json
{
    "status": "Error",
    "message": "[404] Device not found"
}
```

---

## 🎯 Quick Postman Setup

1. Open **Postman**
2. Click **New** → **Request**
3. Set **Method** (GET/POST)
4. Enter **URL**
5. For POST requests:
   - Go to **Headers** tab → Add `Content-Type: application/json`
   - Go to **Body** tab → Select **raw** → Choose **JSON**
   - Paste the JSON body
6. Click **Send**

---

## 📸 Screenshots

### Successful Command:
```
Server Console:
==================================================
📥 RECEIVED COMMAND
   Device ID: fan001
   Command: {'power': True, 'speed': 3}
==================================================
⚡ Power set to: ON
🌀 Speed set to: 3

✅ SUCCESS! Device 'Bedroom Fan' updated
   Current State: Power=ON, Speed=3
==================================================
```

---

## 🔄 To Stop Server

Press `Ctrl+C` in the terminal running the mock server.

---

## 🤖 Run with AI Agent

To test the full Agentic AI flow with the mock server:

```bash
python run_mock_demo.py
```

Then type natural language commands like:
- "Turn on the bedroom fan at speed 3"
- "Switch off fan001"
- "Set living room fan speed to 5"

---

Happy Testing! 🚀
