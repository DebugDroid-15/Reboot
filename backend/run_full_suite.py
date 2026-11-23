import os
import sys
from fastapi.testclient import TestClient

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import app

client = TestClient(app)

def test_full_pipeline():
    print("=" * 60)
    print("RUNNING RE:BOOT COMPREHENSIVE END-TO-END TEST SUITE")
    print("=" * 60)

    # 1. Root Health Check
    res1 = client.get('/')
    print("1. Root Endpoint:", res1.status_code, res1.json())
    assert res1.status_code == 200

    # 2. Preset Scan: Healthy Board
    res2 = client.post('/api/analysis/scan', data={'board_type': 'arduino_uno', 'condition': 'healthy'})
    print("2. Preset Scan (Healthy):", res2.status_code)
    assert res2.status_code == 200
    d2 = res2.json()
    print("   Board Name:", d2["boardName"])
    print("   Electronic Life Index (ELI):", d2["lifeIndex"])
    print("   Subsystems Count:", len(d2["subsystems"]))
    print("   Components Count:", len(d2["components"]))
    assert d2["lifeIndex"] >= 80

    # 3. Preset Scan: Damaged Board
    res3 = client.post('/api/analysis/scan', data={'board_type': 'arduino_uno', 'condition': 'damaged'})
    print("3. Preset Scan (Damaged):", res3.status_code)
    assert res3.status_code == 200
    d3 = res3.json()
    print("   Board Name:", d3["boardName"])
    print("   Electronic Life Index (ELI):", d3["lifeIndex"])
    print("   Targeted Fault Component:", d3["diagnosis"]["affectedComponent"])
    print("   Surgery Steps:", len(d3["repairPlan"]["steps"]))
    print("   Second-Life Recommendation:", d3["secondLife"]["recommendation"])
    assert d3["lifeIndex"] <= 85

    # 4. Live Optical Inference: test_board.jpg
    test_img_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../test_board.jpg"))
    assert os.path.exists(test_img_path), "test_board.jpg must exist"
    
    with open(test_img_path, "rb") as f:
        res4 = client.post(
            "/api/analysis/scan",
            files={"file": ("test_board.jpg", f, "image/jpeg")},
            data={"board_type": "arduino_uno", "condition": "healthy"}
        )
    print("4. Live Vision Inference:", res4.status_code)
    assert res4.status_code == 200
    d4 = res4.json()
    print("   Live Detected Components:", len(d4["components"]))
    print("   Base64 Visual HUD Buffer Length:", len(d4.get("processed_image_base64") or ""))
    print("   Dynamic Diagnosis Observation:", d4["diagnosis"]["observation"])
    assert len(d4["components"]) > 0
    assert d4.get("processed_image_base64") is not None

    # 5. Diagnostic Chat
    res5 = client.post("/api/analysis/chat", json={"board_name": "Arduino Uno R3", "failure_title": "5V Rail Short"})
    print("5. Diagnostic Chat Endpoint:", res5.status_code)
    assert res5.status_code == 200
    resp_text = res5.json()["response"]
    print("   Chat Response Snippet:", resp_text[:80], "...")
    assert "AMS1117" in resp_text

    print("=" * 60)
    print("SUCCESS: ALL 5 CRITICAL TEST PIPELINES PASSED 100%!")
    print("=" * 60)

if __name__ == "__main__":
    test_full_pipeline()
