from fastapi import APIRouter, UploadFile, File, Form
from schemas.models import ElectronicPatient
from pydantic import BaseModel
from datetime import datetime
import sys
import os
import asyncio
import cv2
import numpy as np
import base64
from typing import Optional

# Load environment variables before initializing detectors
from dotenv import load_dotenv
load_dotenv()
import os
print(f"[analysis] VISION_MODE from env = {os.getenv('VISION_MODE')}")

# Add ai_engine to path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from ai_engine.vision.pcb_detector import PCBDetector
from ai_engine.health_engine.life_score import HealthAnalyzer
from ai_engine.diagnosis.fault_engine import FaultEngine
from ai_engine.recommendation.second_life_engine import SecondLifeRecommender
from .demo_data import get_demo_board

router = APIRouter(prefix="/api/analysis", tags=["analysis"])

detector = PCBDetector()
print(f"[analysis] detector vision_mode={detector.vision_mode}, model_available={detector.model_available}")
health_analyzer = HealthAnalyzer()
fault_engine = FaultEngine()
second_life_engine = SecondLifeRecommender()

@router.post("/scan", response_model=ElectronicPatient)
async def scan_board(
    file: Optional[UploadFile] = File(None),
    board_type: str = Form("arduino_uno"),
    condition: str = Form("healthy")
):
    """
    Triggers a board scan, invoking YOLO detection, health scoring, and fault diagnosis dynamically.
    """
    print("[scan_board] ENTER", flush=True)
    patient_data = get_demo_board(board_type, condition)
    
    # Ensure detector uses YOLO when model present
    detector.vision_mode = "YOLO"
    
    if file and file.filename != 'dummy.txt':
        contents = await file.read()
        
        # Choose profile based on condition
        profile_key = f"{board_type}_{condition}"
        detections, annotated_img = detector.detect_components(contents, profile_key)
        
        if annotated_img is not None:
            _, buffer = cv2.imencode('.jpg', annotated_img)
            b64_str = base64.b64encode(buffer).decode('utf-8')
            patient_data["processed_image_base64"] = f"data:image/jpeg;base64,{b64_str}"
            
            # Map detections into the response
            patient_data["components"] = detections
            patient_data["totalComponents"] = len(detections)
            
            # Run Intelligence Engines
            health_results = health_analyzer.calculate_vitals(detections)
            patient_data["lifeIndex"] = health_results["lifeIndex"]
            patient_data["vitals"] = health_results["vitals"]
            patient_data["subsystems"] = health_results["subsystems"]
            
            diagnosis_results = fault_engine.diagnose(detections)
            patient_data["diagnosis"] = diagnosis_results["diagnosis"]
            patient_data["repairPlan"] = diagnosis_results["repairPlan"]
            
            patient_data["secondLife"] = second_life_engine.recommend(health_results["lifeIndex"], detections)
            
            patient_data["status"] = "Analyzed" if health_results["lifeIndex"] > 50 else "Critical"
                
        await asyncio.sleep(0.5)  # Simulate processing time
    
    return patient_data

class ChatRequest(BaseModel):
    failure_title: str
    board_name: str

@router.post("/chat")
async def diagnostic_chat(req: ChatRequest):
    await asyncio.sleep(1) # Simulate LLM thinking
    
    # Mock LLM response based on failure
    if "5V Rail Short" in req.failure_title:
        return {
            "response": f"**Diagnostic Analysis for {req.board_name}:**\n\n1. **Root Cause**: The AMS1117 5V regulator has suffered thermal runaway or overvoltage, causing a short to ground.\n2. **Replacement Cost**: 1x AMS1117-5.0 (approx. $0.15 in bulk).\n3. **Repair Procedure**:\n   - Apply flux to the three pins and the large thermal pad.\n   - Use hot air at 350°C to lift the faulty component.\n   - Clean pads with solder wick, apply fresh solder paste, and seat the new regulator.\n4. **ROI**: Replacing this $0.15 component salvages a $20 board. Expected lifespan extension: 3-5 years."
        }
    elif "Boot Loop" in req.failure_title:
        return {
            "response": f"**Diagnostic Analysis for {req.board_name}:**\n\n1. **Root Cause**: The 3.3V LDO is failing to supply the ~500mA peak current needed during WiFi calibration, causing brownout resets.\n2. **Replacement Cost**: 1x AMS1117-3.3 ($0.15).\n3. **Repair Procedure**: Use hot air rework (350°C) to replace the LDO.\n4. **ROI**: Salvages a $10 IoT node for cents."
        }
    else:
        return {"response": "General diagnostic information not available."}
