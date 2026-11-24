from fastapi import APIRouter, UploadFile, File, Form
from schemas.models import ElectronicPatient, HILTelemetryData, StructuralIntelligenceData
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
from ai_engine.recommendation.repair_engine import IntelligentRepairAssistant
from ai_engine.digital_twin.pcb_structural_intelligence import PCBStructuralIntelligence
from ai_engine.circuit.circuit_understanding_engine import get_circuit_understanding_engine
from ai_engine.datasheet.datasheet_engine import get_datasheet_engine
from hardware.hil_diagnostic_engine import get_hil_engine
from .demo_data import get_demo_board

router = APIRouter(prefix="/api/analysis", tags=["analysis"])

detector = PCBDetector()
print(f"[analysis] detector vision_mode={detector.vision_mode}, model_available={detector.model_available}")
health_analyzer = HealthAnalyzer()
multi_modal_engine = MultiModalFaultEngine()
second_life_engine = SecondLifeRecommender()
repair_assistant = IntelligentRepairAssistant()
structural_intel = PCBStructuralIntelligence()
circuit_engine = get_circuit_understanding_engine()
datasheet_engine = get_datasheet_engine()
hil_engine = get_hil_engine()

@router.post("/scan", response_model=ElectronicPatient)
async def scan_board(
    file: Optional[UploadFile] = File(None),
    board_type: str = Form("arduino_uno"),
    condition: str = Form("healthy")
):
    """
    Triggers a board scan, invoking YOLO detection, structural intelligence, health scoring,
    multi-modal HIL fault diagnosis, and repair assistance dynamically.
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
            
            # 1. Structural Intelligence & Relationship Graph
            struct_res = structural_intel.analyze_board_structure(
                detections=detections,
                img_shape=annotated_img.shape,
                board_type=board_type
            )
            patient_data["structuralIntelligence"] = {
                "total_nodes": struct_res["total_nodes"],
                "functional_sections": struct_res["functional_sections"],
                "graph_density": struct_res["graph_density"]
            }
            
            # 2. Health & Vitals
            health_results = health_analyzer.calculate_vitals(detections)
            patient_data["lifeIndex"] = health_results["lifeIndex"]
            patient_data["vitals"] = health_results["vitals"]
            patient_data["subsystems"] = health_results["subsystems"]
            
            # 3. Multi-Modal Fault Diagnosis (Optical + Electrical Correlation)
            multi_modal_res = multi_modal_engine.diagnose_multimodal(
                detections=detections,
                board_type=board_type
            )
            patient_data["diagnosis"] = multi_modal_res["diagnosis"]
            patient_data["hilTelemetry"] = multi_modal_res.get("hilReport")
            
            # 4. Intelligent Repair Assistant (Compatibility Matrix & Health Projection)
            affected_comp = multi_modal_res["diagnosis"]["affectedComponent"]
            severity = multi_modal_res["diagnosis"]["severity"]
            repair_strat = repair_assistant.evaluate_repair_strategy(
                affected_component=affected_comp,
                current_life_index=health_results["lifeIndex"],
                severity=severity
            )
            
            base_plan = multi_modal_res["repairPlan"]
            base_plan["compatibleAlternatives"] = repair_strat["compatible_alternatives"]
            base_plan["projectedLifeIndexPostRepair"] = repair_strat["projected_life_index_post_repair"]
            base_plan["verificationChecklist"] = repair_strat["verification_checklist"]
            patient_data["repairPlan"] = base_plan
            
            # 5. Second-Life Circular Intelligence
            patient_data["secondLife"] = second_life_engine.recommend(health_results["lifeIndex"], detections)
            patient_data["status"] = "Analyzed" if health_results["lifeIndex"] > 50 else "Critical"

            # 6. Full-Board Silkscreen Neural OCR & Circuit Understanding
            ocr_elements = detector.identifier.marking_analyzer.extract_full_board_text(annotated_img)
            circuit_res = circuit_engine.analyze_circuit(
                components=detections,
                ocr_texts=ocr_elements,
                hil_telemetry=multi_modal_res.get("hilReport"),
                img_shape=annotated_img.shape
            )
            patient_data["circuitUnderstanding"] = circuit_res

            # 7. Intelligent Datasheet Retrieval
            patient_data["datasheets"] = datasheet_engine.get_datasheets_for_components(detections)

            # 8. Deep Diagnostic Root Cause Analysis
            patient_data["rootCauseAnalysis"] = multi_modal_res.get("rootCauseAnalysis")
                
        await asyncio.sleep(0.3)
    else:
        # For preset/demo scans, ensure structural & HIL telemetry is also populated
        hil_sim = multi_modal_engine.diagnose_multimodal(
            detections=patient_data["components"],
            board_type=board_type
        )
        patient_data["hilTelemetry"] = hil_sim.get("hilReport")
        patient_data["rootCauseAnalysis"] = hil_sim.get("rootCauseAnalysis")
        
        affected = patient_data["diagnosis"]["affectedComponent"]
        sev = patient_data["diagnosis"]["severity"]
        repair_strat = repair_assistant.evaluate_repair_strategy(
            affected_component=affected,
            current_life_index=patient_data["lifeIndex"],
            severity=sev
        )
        patient_data["repairPlan"]["compatibleAlternatives"] = repair_strat["compatible_alternatives"]
        patient_data["repairPlan"]["projectedLifeIndexPostRepair"] = repair_strat["projected_life_index_post_repair"]
        patient_data["repairPlan"]["verificationChecklist"] = repair_strat["verification_checklist"]
        
        patient_data["structuralIntelligence"] = {
            "total_nodes": len(patient_data["components"]),
            "functional_sections": [
                { "name": "Power Section", "status": "Fault" if "AMS1117" in affected else "Nominal", "voltage_rail": "5V / 3.3V / VIN", "active_node_count": 2 },
                { "name": "Processing Core", "status": "Nominal", "voltage_rail": "5V VCC", "active_node_count": 2 },
                { "name": "Communication Bus", "status": "Nominal", "voltage_rail": "5V USB", "active_node_count": 1 },
                { "name": "I/O Header Matrix", "status": "Nominal", "voltage_rail": "GPIO", "active_node_count": 1 }
            ],
            "graph_density": 0.83
        }

        # Circuit understanding & Datasheets for preset boards
        patient_data["circuitUnderstanding"] = circuit_engine.analyze_circuit(
            components=patient_data["components"],
            ocr_texts=[],
            hil_telemetry=patient_data.get("hilTelemetry")
        )
        patient_data["datasheets"] = datasheet_engine.get_datasheets_for_components(patient_data["components"])
    
    return patient_data

@router.get("/datasheet/{part_number}")
async def get_component_datasheet(part_number: str):
    """Retrieves technical semiconductor datasheet for an identified part number."""
    return datasheet_engine.get_datasheet_for_component(part_number)

class ManualMeasurementInput(BaseModel):
    board_type: str = "arduino_uno"
    measurements: List[Dict[str, Any]]
    source: str = "manual_dmm"

@router.post("/hil/evaluate")
async def evaluate_hil_measurements(req: ManualMeasurementInput):
    report = hil_engine.evaluate_measurements(
        board_type=req.board_type,
        raw_measurements=req.measurements,
        source=req.source
    )
    return report.dict()

class PostRepairInput(BaseModel):
    board_type: str = "arduino_uno"
    repaired_component: str
    pre_repair_life_index: int
    measurements: List[Dict[str, Any]]
    source: str = "manual_dmm"

@router.post("/hil/post-repair-verify")
async def verify_post_repair_endpoint(req: PostRepairInput):
    """
    Submits post-repair bench verification measurements to certify recovery.
    """
    result = hil_engine.verify_post_repair(
        board_type=req.board_type,
        repaired_component=req.repaired_component,
        post_measurements=req.measurements,
        pre_repair_life_index=req.pre_repair_life_index,
        source=req.source
    )
    return result.dict()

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
