"""
Run the Atomberg IoT Demo with Mock Server
This script starts the mock server and then runs the demo
"""
import subprocess
import threading
import time
import os
import sys

# Set up mock server mode
os.environ["USE_MOCK_SERVER"] = "true"

def run_mock_server():
    """Run the mock server in a separate thread"""
    from mock_server import app
    app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 ATOMBERG AGENTIC AI + IOT DEMO (MOCK MODE)")
    print("="*60)
    
    # Start mock server in background thread
    print("\n📡 Starting Mock Server...")
    server_thread = threading.Thread(target=run_mock_server, daemon=True)
    server_thread.start()
    time.sleep(2)  # Wait for server to start
    
    print("✅ Mock Server running at http://localhost:5000")
    print("\n📱 Available Devices:")
    print("   • 3c84275783dc: Living Room Fan")
    print("   • fan001: Bedroom Fan")
    print("   • fan002: Kitchen Fan")
    print("\n" + "="*60)
    
    # Now run the demo
    from agent import graph
    from langchain_core.messages import HumanMessage
    
    print("\n**** Welcome to the world of Agentic IOT (MOCK MODE) ****")
    
    while True:
        print("\nEnter your command to operate fan (or 'quit' to exit):")
        command = input("> ")
        
        if command.lower() in ['quit', 'exit', 'q']:
            print("\nGoodbye! 👋")
            break
        
        if not command.strip():
            continue
            
        try:
            result = graph.invoke({
                "messages": [HumanMessage(content=command)]
            })
            
            # Print a cleaner output
            print("\n" + "-"*40)
            print("📤 AGENT RESPONSE:")
            last_msg = result["messages"][-1]
            print(f"   {last_msg.content}")
            print("-"*40)
            
        except Exception as e:
            print(f"\n❌ Error: {e}")
