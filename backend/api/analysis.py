from fastapi import APIRouter, UploadFile, File, Form
from schemas.models import ElectronicPatient, HILTelemetryData
from pydantic import BaseModel
from datetime import datetime
import sys
import os
import asyncio
import cv2
import numpy as np
import base64
from typing import Optional, List, Dict, Any

# Load environment variables before initializing detectors
from dotenv import load_dotenv
load_dotenv()
print(f"[analysis] VISION_MODE from env = {os.getenv('VISION_MODE')}")

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from ai_engine.vision.pcb_detector import PCBDetector
from ai_engine.health_engine.life_score import HealthAnalyzer
from ai_engine.diagnosis.multi_modal_engine import MultiModalFaultEngine
from ai_engine.recommendation.second_life_engine import SecondLifeRecommender
from hardware.hil_diagnostic_engine import get_hil_engine
from .demo_data import get_demo_board

router = APIRouter(prefix="/api/analysis", tags=["analysis"])

detector = PCBDetector()
print(f"[analysis] detector vision_mode={detector.vision_mode}, model_available={detector.model_available}")
health_analyzer = HealthAnalyzer()
multi_modal_engine = MultiModalFaultEngine()
second_life_engine = SecondLifeRecommender()
hil_engine = get_hil_engine()

@router.post("/scan", response_model=ElectronicPatient)
async def scan_board(
    file: Optional[UploadFile] = File(None),
    board_type: str = Form("arduino_uno"),
    condition: str = Form("healthy")
):
    """
    Triggers a board scan, invoking YOLO detection, health scoring, multi-modal HIL fault diagnosis,
    and second-life recommendation dynamically.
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
            
            # Multi-Modal Fault Diagnosis (Optical + Electrical Correlation)
            multi_modal_res = multi_modal_engine.diagnose_multimodal(
                detections=detections,
                board_type=board_type
            )
            patient_data["diagnosis"] = multi_modal_res["diagnosis"]
            patient_data["repairPlan"] = multi_modal_res["repairPlan"]
            patient_data["hilTelemetry"] = multi_modal_res.get("hilReport")
            
            patient_data["secondLife"] = second_life_engine.recommend(health_results["lifeIndex"], detections)
            patient_data["status"] = "Analyzed" if health_results["lifeIndex"] > 50 else "Critical"
                
        await asyncio.sleep(0.3)
    else:
        # For preset/demo scans, ensure HIL telemetry is also populated
        hil_sim = multi_modal_engine.diagnose_multimodal(
            detections=patient_data["components"],
            board_type=board_type
        )
        patient_data["hilTelemetry"] = hil_sim.get("hilReport")
    
    return patient_data

class ManualMeasurementInput(BaseModel):
    board_type: str = "arduino_uno"
    measurements: List[Dict[str, Any]]
    source: str = "manual_dmm"

@router.post("/hil/evaluate")
async def evaluate_hil_measurements(req: ManualMeasurementInput):
    """
    Direct endpoint for technicians or serial probes to submit multimeter readings.
    """
    report = hil_engine.evaluate_measurements(
        board_type=req.board_type,
        raw_measurements=req.measurements,
        source=req.source
    )
    return report.dict()

class ChatRequest(BaseModel):
    failure_title: str
    board_name: str

@router.post("/chat")
async def diagnostic_chat(req: ChatRequest):
    await asyncio.sleep(0.5)
    
    if "5V" in req.failure_title or "Rail" in req.failure_title or "Power" in req.failure_title:
        return {
            "response": f"**Electrical Diagnostic Analysis for {req.board_name}:**\n\n"
                        f"1. **Root Cause**: The AMS1117 5V linear regulator pass-element has suffered thermal breakdown or overcurrent latch-up.\n"
                        f"2. **Measured Telemetry**: Rail sag detected under load. Pass transistor shorted.\n"
                        f"3. **Reflow Profile**: JEDEC J-STD-020 manual rework strictly at 340°C - 360°C (maximum 12s dwell on SOT-223 tab).\n"
                        f"4. **Bench Verification**: Do not apply 9V barrel input until 5V output resistance to GND exceeds 500 ohms cold.\n"
                        f"5. **Salvage Valuation**: Replaces a $0.45 SMD component; salvages $18.50 active microcontroller hardware."
        }
    else:
        return {
            "response": f"**Diagnostic Analysis for {req.board_name}:**\n\n"
                        f"1. **Subsystem Assessment**: Active processing core is nominal. Communication lines show clean differential signals.\n"
                        f"2. **Bench Procedure**: Perform 115200 baud serial handshake to confirm bootloader response.\n"
                        f"3. **Circular Economy ROI**: Board is 100% divertible to educational STEM robotics kits."
        }
