from fastapi import APIRouter, UploadFile, File, Form, HTTPException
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
from ai_engine.diagnosis.fault_localization_engine import get_fault_localization_engine
from ai_engine.health_engine.resurrection_assessor import ResurrectionAssessor
from hardware.serial_telemetry_bridge import get_serial_telemetry_bridge
from hardware.hil_diagnostic_engine import get_hil_engine
from .demo_data import get_demo_board

router = APIRouter(prefix="/api/analysis", tags=["analysis"])

# In-memory diagnostic session cache for patient lifecycle tracking
_ACTIVE_SESSIONS: Dict[str, Dict[str, Any]] = {}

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
fault_locator = get_fault_localization_engine()
resurrection_assessor = ResurrectionAssessor()
telemetry_bridge = get_serial_telemetry_bridge()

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
            base_plan["difficultyRating"] = repair_strat.get("difficulty_rating", "Intermediate (Standard Hot-Air SMD Rework)")
            base_plan["estimatedReworkTimeMinutes"] = repair_strat.get("estimated_rework_time_minutes", 15)
            base_plan["equipmentRequired"] = repair_strat.get("equipment_required", [])
            base_plan["isolationRule"] = repair_strat.get("isolation_rule")
            patient_data["repairPlan"] = base_plan
            
            # 5. Second-Life Circular Intelligence
            patient_data["secondLife"] = second_life_engine.recommend(health_results["lifeIndex"], detections)
            patient_data["status"] = "Analyzed" if health_results["lifeIndex"] > 50 else "Critical"

            # 6. Full-Board Silkscreen Neural OCR & Circuit Understanding
            # Decode clean unannotated image so OCR reads actual PCB silkscreen instead of YOLO HUD labels
            raw_np = np.frombuffer(contents, np.uint8)
            clean_img = cv2.imdecode(raw_np, cv2.IMREAD_COLOR)
            ocr_target = clean_img if clean_img is not None else annotated_img
            try:
                ocr_elements = await asyncio.wait_for(
                    asyncio.to_thread(detector.identifier.marking_analyzer.extract_full_board_text, ocr_target),
                    timeout=4.0
                )
            except asyncio.TimeoutError:
                print("[scan_board] Full-board RapidOCR exceeded 4.0s budget; continuing with component-level markings.")
                ocr_elements = []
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

            # 9. Cascading Failure Localization & Next Informative Measurement (Phase 7)
            loc_res = fault_locator.localize_faults(
                components=detections,
                hil_telemetry=multi_modal_res.get("hilReport"),
                board_type=board_type
            )
            patient_data["cascadingRisks"] = loc_res.get("cascading_risks", [])
            patient_data["nextInformativeMeasurement"] = loc_res.get("next_most_informative_measurement")
                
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
        patient_data["repairPlan"]["difficultyRating"] = repair_strat.get("difficulty_rating", "Intermediate (Standard Hot-Air SMD Rework)")
        patient_data["repairPlan"]["estimatedReworkTimeMinutes"] = repair_strat.get("estimated_rework_time_minutes", 15)
        patient_data["repairPlan"]["equipmentRequired"] = repair_strat.get("equipment_required", [])
        patient_data["repairPlan"]["isolationRule"] = repair_strat.get("isolation_rule")
        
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

        # Phase 7 Fault Localization & Cascading Risks for preset boards
        loc_res = fault_locator.localize_faults(
            components=patient_data["components"],
            hil_telemetry=patient_data.get("hilTelemetry"),
            board_type=board_type
        )
        patient_data["cascadingRisks"] = loc_res.get("cascading_risks", [])
        patient_data["nextInformativeMeasurement"] = loc_res.get("next_most_informative_measurement")
    
    # Cache session in-memory
    _ACTIVE_SESSIONS[patient_data["patientId"]] = patient_data
    return patient_data

@router.post("/scan-sample", response_model=ElectronicPatient)
async def scan_sample_board(
    board_type: str = Form("arduino_uno"),
    condition: str = Form("power_failure")
):
    """
    Runs live YOLOv8 + RapidOCR optical pipeline against the bundled sample PCB (test_board.jpg)
    for instant, reproducible live hardware demonstrations.
    """
    sample_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../test_board.jpg"))
    if not os.path.exists(sample_path):
        raise HTTPException(status_code=404, detail="Sample PCB image (test_board.jpg) not found.")

    class SampleUpload:
        filename = "test_board.jpg"
        async def read(self):
            with open(sample_path, "rb") as f:
                return f.read()

    return await scan_board(file=SampleUpload(), board_type=board_type, condition=condition)

@router.get("/sessions")
async def list_recent_sessions():
    """Returns summary list of all stored diagnostic patient sessions."""
    sessions_summary = []
    for pid, p in _ACTIVE_SESSIONS.items():
        sessions_summary.append({
            "patientId": pid,
            "boardName": p.get("boardName", "Unknown Board"),
            "status": p.get("status", "Unknown"),
            "lifeIndex": p.get("lifeIndex", 0),
            "affectedComponent": p.get("diagnosis", {}).get("affectedComponent", "N/A") if isinstance(p.get("diagnosis"), dict) else getattr(p.get("diagnosis"), "affectedComponent", "N/A"),
            "totalComponents": p.get("totalComponents", 0),
            "timestamp": datetime.now().isoformat()
        })
    return {"sessions": sessions_summary, "total": len(sessions_summary)}

@router.get("/session/{patient_id}")
async def get_patient_session(patient_id: str):
    """Retrieves complete diagnostic session record by patient ID."""
    if patient_id not in _ACTIVE_SESSIONS:
        raise HTTPException(status_code=404, detail=f"Patient session '{patient_id}' not found.")
    return _ACTIVE_SESSIONS[patient_id]

@router.get("/model-status")
async def get_model_status():
    """Returns status of AI vision models, OCR engines, and confidence parameters."""
    marking_analyzer = getattr(detector.identifier, "marking_analyzer", None)
    rapid_ocr_active = getattr(marking_analyzer, "rapid_ocr_available", False) if marking_analyzer else False
    return {
        "vision_mode": detector.vision_mode,
        "model_available": detector.model_available,
        "yolo_model_path": getattr(detector, "model_path", "weights/best.pt"),
        "confidence_threshold": detector.conf_threshold,
        "rapid_ocr_available": rapid_ocr_active,
        "ocr_engine": "RapidOCR (PP-OCRv6 ONNX)" if rapid_ocr_active else "OpenCV Morphological Fallback",
        "status": "ready"
    }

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
    patient_id: Optional[str] = None
    board_type: str = "arduino_uno"
    repaired_component: str
    pre_repair_life_index: int
    measurements: List[Dict[str, Any]]
    source: str = "manual_dmm"

@router.post("/hil/post-repair-verify")
async def verify_post_repair_endpoint(req: PostRepairInput):
    """
    Submits post-repair bench verification measurements to certify recovery.
    Integrates empirical assessment, tolerance checking, and official Resurrection Certificate generation.
    """
    hil_result = hil_engine.verify_post_repair(
        board_type=req.board_type,
        repaired_component=req.repaired_component,
        post_measurements=req.measurements,
        pre_repair_life_index=req.pre_repair_life_index,
        source=req.source
    )
    
    cert_patient_id = req.patient_id or f"PAT-{req.board_type.upper()[:4]}"
    cert_result = resurrection_assessor.assess_resurrection(
        board_type=req.board_type,
        patient_id=cert_patient_id,
        repaired_component=req.repaired_component,
        pre_repair_life_index=req.pre_repair_life_index,
        post_measurements=req.measurements,
        instrumentation_source=req.source
    )
    
    combined = hil_result.dict()
    combined["resurrection_certificate"] = cert_result["resurrection_certificate"]
    combined["resurrection_status"] = cert_result["resurrection_status"]
    combined["is_certified"] = cert_result["is_certified"]
    combined["updated_vitals"] = cert_result["updated_vitals"]

    # If linked to an active session, update patient record directly
    if req.patient_id and req.patient_id in _ACTIVE_SESSIONS:
        patient = _ACTIVE_SESSIONS[req.patient_id]
        patient["resurrectionCertificate"] = cert_result.get("resurrection_certificate")
        if cert_result.get("is_certified"):
            patient["status"] = "Resurrected"
            cert = cert_result.get("resurrection_certificate", {})
            patient["lifeIndex"] = cert.get("post_repair_life_index", patient.get("lifeIndex", 0))
            if cert_result.get("updated_vitals"):
                patient["vitals"] = cert_result.get("updated_vitals")
        else:
            patient["status"] = "Repair Verification Failed"
        _ACTIVE_SESSIONS[req.patient_id] = patient

    return combined

@router.get("/hil/ports")
async def get_hil_ports():
    """Lists available USB-Serial COM ports and current bridge connection state."""
    ports = telemetry_bridge.scan_serial_ports()
    return {
        "ports": ports,
        "connected_port": telemetry_bridge.connected_port,
        "is_connected": (telemetry_bridge.active_serial is not None),
        "calibration": telemetry_bridge.get_calibration_metadata()
    }

class SerialConnectRequest(BaseModel):
    port: str
    baudrate: int = 115200

@router.post("/hil/connect")
async def connect_hil_port(req: SerialConnectRequest):
    """Connects to a physical HIL USB-Serial port or switches to calibrated simulator."""
    return telemetry_bridge.connect(port_name=req.port, baudrate=req.baudrate)

@router.post("/hil/disconnect")
async def disconnect_hil_port():
    """Disconnects from active USB-Serial port."""
    return telemetry_bridge.disconnect()

@router.get("/hil/live-sample")
async def sample_live_hardware(board_type: str = "arduino_uno", is_fault: bool = False):
    """Samples live telemetry from connected USB probe or calibrated boundary-scan simulator."""
    return telemetry_bridge.read_telemetry(board_type=board_type, is_fault_condition=is_fault)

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
