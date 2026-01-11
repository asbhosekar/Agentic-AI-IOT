"""
Mock Atomberg IoT API Server
Simulates the Atomberg cloud API for testing purposes
"""
from flask import Flask, request, jsonify

app = Flask(__name__)

# Simulated device states
devices = {
    "3c84275783dc": {"name": "Living Room Fan", "power": False, "speed": 0, "online": True},
    "fan001": {"name": "Bedroom Fan", "power": False, "speed": 0, "online": True},
    "fan002": {"name": "Kitchen Fan", "power": True, "speed": 2, "online": True},
}

@app.route("/")
def home():
    """Welcome page with API documentation"""
    return """
    <html>
    <head><title>Mock Atomberg IoT Server</title></head>
    <body style="font-family: Arial; padding: 20px; background: #1a1a2e; color: #eee;">
        <h1>🏠 Mock Atomberg IoT Server</h1>
        <h2>Available Endpoints:</h2>
        <table border="1" cellpadding="10" style="border-collapse: collapse;">
            <tr style="background: #16213e;"><th>Method</th><th>Endpoint</th><th>Description</th></tr>
            <tr><td>GET</td><td><a href="/v1/list_devices" style="color: #0f0;">/v1/list_devices</a></td><td>List all devices</td></tr>
            <tr><td>GET</td><td><a href="/v1/get_access_token" style="color: #0f0;">/v1/get_access_token</a></td><td>Get access token</td></tr>
            <tr><td>GET</td><td>/v1/get_device_state?device_id=fan001</td><td>Get device state</td></tr>
            <tr><td>POST</td><td>/v1/send_command</td><td>Send command to device</td></tr>
        </table>
        <h2>📱 Available Devices:</h2>
        <ul>
            <li><b>3c84275783dc</b> - Living Room Fan</li>
            <li><b>fan001</b> - Bedroom Fan</li>
            <li><b>fan002</b> - Kitchen Fan</li>
        </ul>
        <h2>📝 Example POST body for /v1/send_command:</h2>
        <pre style="background: #0f3460; padding: 15px; border-radius: 5px;">
{
  "device_id": "fan001",
  "command": {
    "power": true,
    "speed": 3
  }
}
        </pre>
    </body>
    </html>
    """

@app.route("/v1/get_access_token", methods=["GET"])
def get_access_token():
    """Simulate token generation"""
    # Return a fake but valid-looking JWT token
    fake_token = "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJleHAiOjk5OTk5OTk5OTl9.fake_signature"
    return jsonify({
        "status": "Success",
        "message": {"access_token": fake_token}
    })

@app.route("/v1/send_command", methods=["POST"])
def send_command():
    """Simulate device control"""
    data = request.json
    device_id = data.get("device_id")
    command = data.get("command", {})
    
    print(f"\n{'='*50}")
    print(f"📥 RECEIVED COMMAND")
    print(f"   Device ID: {device_id}")
    print(f"   Command: {command}")
    print(f"{'='*50}")
    
    # Check if device exists
    if device_id not in devices:
        print(f"❌ Device not found: {device_id}")
        return jsonify({"status": "Error", "message": "[404] Device not found"}), 404
    
    device = devices[device_id]
    
    # Check if device is online
    if not device["online"]:
        print(f"❌ Device offline: {device_id}")
        return jsonify({"status": "Error", "message": "Device is offline"}), 200
    
    # Apply commands
    if "power" in command:
        device["power"] = command["power"]
        print(f"⚡ Power set to: {'ON' if device['power'] else 'OFF'}")
    
    if "speed" in command:
        device["speed"] = command["speed"]
        print(f"🌀 Speed set to: {device['speed']}")
    
    print(f"\n✅ SUCCESS! Device '{device['name']}' updated")
    print(f"   Current State: Power={'ON' if device['power'] else 'OFF'}, Speed={device['speed']}")
    print(f"{'='*50}\n")
    
    return jsonify({
        "status": "Success",
        "message": f"Command executed successfully",
        "device_state": {
            "device_id": device_id,
            "name": device["name"],
            "power": device["power"],
            "speed": device["speed"]
        }
    })

@app.route("/v1/get_device_state", methods=["GET"])
def get_device_state():
    """Get current state of a device"""
    device_id = request.args.get("device_id")
    if device_id not in devices:
        return jsonify({"status": "Error", "message": "Device not found"}), 404
    
    device = devices[device_id]
    return jsonify({
        "status": "Success",
        "device": {
            "device_id": device_id,
            "name": device["name"],
            "power": device["power"],
            "speed": device["speed"],
            "online": device["online"]
        }
    })

@app.route("/v1/list_devices", methods=["GET"])
def list_devices():
    """List all available devices"""
    device_list = [
        {"device_id": did, **info} for did, info in devices.items()
    ]
    return jsonify({"status": "Success", "devices": device_list})

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🏠 MOCK ATOMBERG IoT SERVER")
    print("="*60)
    print("\n📱 Available Devices:")
    for did, info in devices.items():
        print(f"   • {did}: {info['name']} (Power: {'ON' if info['power'] else 'OFF'}, Speed: {info['speed']})")
    print("\n🌐 Server running at: http://localhost:5000")
    print("="*60 + "\n")
    
    app.run(host="0.0.0.0", port=5000, debug=True)
