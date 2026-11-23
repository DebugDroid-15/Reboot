import requests
import json
import asyncio
import websockets

BASE_URL = "http://127.0.0.1:8000"

def test_scan():
    print("=== Testing /api/analysis/scan ===")
    response = requests.post(f"{BASE_URL}/api/analysis/scan")
    if response.status_code == 200:
        data = response.json()
        print(f"Board ID: {data['board_id']}")
        print(f"Overall Viability: {data['overall_viability']}%")
        print(f"Components Detected: {len(data['components'])}")
        print(json.dumps(data, indent=2))
    else:
        print(f"Error: {response.status_code}")
    print("\n")

def test_recommendation():
    print("=== Testing /api/recommendation/second-life/RB-0x9A4F2 ===")
    response = requests.get(f"{BASE_URL}/api/recommendation/second-life/RB-0x9A4F2")
    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code}")
    print("\n")

async def test_telemetry_stream():
    print("=== Testing WebSocket /api/telemetry/stream ===")
    uri = "ws://127.0.0.1:8000/api/telemetry/stream"
    try:
        async with websockets.connect(uri) as websocket:
            while True:
                message = await websocket.recv()
                log = json.loads(message)
                print(f"[{log['level'].upper()}] {log['message']}")
    except websockets.exceptions.ConnectionClosed:
        print("Stream ended.")
    except Exception as e:
        print(f"WebSocket error: {e}")

if __name__ == "__main__":
    print("Testing FastAPI Backend...\n")
    test_scan()
    test_recommendation()
    
    # Run async websocket test
    asyncio.run(test_telemetry_stream())
