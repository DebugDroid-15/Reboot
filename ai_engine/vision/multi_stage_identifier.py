"""
RE:BOOT Multi-Stage Component Identification Engine
Pipelines:
Stage 1: YOLO Object Detection (Generic bounding box)
Stage 2: Package Geometry & Aspect Ratio Analysis (DIP, QFP, SOT-223, SOIC, Can)
Stage 3: Optical Markings & Pin Count Estimation (PCBMarkingAnalyzer)
Stage 4: RE-ECD Catalog Grounding & Specification Retrieval
Stage 5: Board Profile Grounding (Secondary confidence-boosting fallback)

Strictly outputs classification tiers:
- "Identified": Full part-number match with pinout & specifications
- "Classified": Validated package type (e.g. "DIP-28 IC Package", "SOT-223 LDO")
- "Detected": Raw optical bounding box with generic category
"""

import os
import cv2
import numpy as np
from typing import Dict, Any, List, Optional
from ai_engine.digital_twin.component_database import get_component_info, _GLOBAL_DATASET
from ai_engine.vision.pcb_marking_analyzer import PCBMarkingAnalyzer

class MultiStageComponentIdentifier:
    def __init__(self):
        self.marking_analyzer = PCBMarkingAnalyzer()
        self.dataset = _GLOBAL_DATASET

    def identify_component(
        self,
        clean_pcb: np.ndarray,
        raw_box: tuple,
        class_name: str,
        visual_score: float,
        profile_candidate: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        x1, y1, x2, y2 = raw_box
        w = max(1, x2 - x1)
        h = max(1, y2 - y1)
        aspect = float(w) / float(h)
        
        # Crop ROI
        roi = clean_pcb[y1:y2, x1:x2]
        
        # Stage 3: Marking & pin count extraction
        ocr_result = self.marking_analyzer.extract_markings_from_roi(roi, class_name)
        extracted_text = ocr_result.get("raw_text", "")
        ref_des = ocr_result.get("reference_designator")
        pin_count = ocr_result.get("pin_count_estimate")

        # Package Classification
        package_type = self._classify_package(class_name, aspect, w, h, pin_count)

        # Stage 4 & 5: Determine identity
        identified_mpn = None
        evidence_source = None
        confidence_level = "Detected"

        # Check direct text match in RE-ECD
        if extracted_text:
            direct_match = self.dataset.get_by_part_number(extracted_text)
            if direct_match:
                identified_mpn = direct_match["part_number"]
                evidence_source = f"Optical Marking OCR Match: '{extracted_text}'"
                confidence_level = "Identified"
            else:
                # Check MPN fragments
                text_up = extracted_text.upper()
                for comp in self.dataset.records.values():
                    pn = comp["part_number"]
                    norm_pn = pn.upper().replace("-", "")
                    if len(norm_pn) >= 4 and (norm_pn in text_up or any(part in text_up for part in [pn.split("-")[0], "328P", "1117", "16U2", "CH340", "CP2102", "ESP32", "RP2040"] if len(part) >= 4)):
                        if comp.get("category", "").upper() in class_name.upper() or class_name.upper() in comp.get("category", "").upper() or "IC" in class_name.upper():
                            identified_mpn = pn
                            evidence_source = f"OCR Substring Match: '{pn}' via '{extracted_text}'"
                            confidence_level = "Identified"
                            break

        # Check profile grounding fallback
        if not identified_mpn and profile_candidate:
            identified_mpn = profile_candidate.get("name")
            evidence_source = f"Board Profile Reference Coordinate Match ({profile_candidate.get('board_id', 'profile')})"
            confidence_level = "Identified"

        # Inferred architectural identification (Profile-Independent Reasoning)
        if not identified_mpn:
            if "ic" in class_name.lower() or "mcu" in class_name.lower():
                if aspect > 2.2 and (pin_count == 28 or w > 80):
                    identified_mpn = "ATmega328P / DIP-28 Compatible Microcontroller"
                    evidence_source = "DIP-28 Aspect Ratio & Lead Geometry"
                    confidence_level = "Classified"
                elif 0.8 <= aspect <= 1.2 and w > 40:
                    identified_mpn = "QFP/QFN Active Silicon Processor"
                    evidence_source = "Square Quad-Flat Perimeter Package"
                    confidence_level = "Classified"
            elif "ldo" in class_name.lower() or "transistor" in class_name.lower():
                if 0.5 <= aspect <= 2.2:
                    identified_mpn = "AMS1117 / SOT-223 Low-Dropout Linear Regulator"
                    evidence_source = "SOT-223 3-Lead + Thermal Tab Signature"
                    confidence_level = "Classified"
            elif "clock" in class_name.lower():
                identified_mpn = "16.000MHz Quartz Crystal Resonator"
                evidence_source = "HC-49S Metallic Resonator Package"
                confidence_level = "Classified"

        # Final Name & Catalog Record Retrieval
        final_name = identified_mpn if identified_mpn else class_name.upper()
        catalog_info = get_component_info(final_name, class_name)

        return {
            "name": final_name,
            "type": class_name.capitalize(),
            "package_type": package_type,
            "reference_designator": ref_des,
            "pin_count_estimate": pin_count,
            "intelligence_tier": confidence_level,
            "evidence_source": evidence_source if evidence_source else "Generic YOLO Class Prediction",
            "role": catalog_info.get("functional_role", catalog_info.get("description", "Verified Component")),
            "subsystem": catalog_info.get("subsystem", "Input/Output"),
            "importance": catalog_info.get("importance", "Medium"),
            "voltage_nominal": catalog_info.get("voltage_nominal", "Standard Logic"),
            "is_profile_independent": (profile_candidate is None)
        }

    def _classify_package(self, class_name: str, aspect: float, w: int, h: int, pin_count: Optional[int]) -> str:
        type_up = class_name.upper()
        if "IC" in type_up:
            if aspect > 2.2:
                return "DIP-28 / Dual In-Line"
            elif 0.8 <= aspect <= 1.2:
                return "QFP-32 / QFN Quad Flat"
            return "SOIC Small Outline"
        elif "TRANSISTOR" in type_up or "LDO" in type_up:
            return "SOT-223 / TO-252"
        elif "CLOCK" in type_up:
            return "HC-49S / SMD-5032"
        elif "CAPACITOR" in type_up:
            return "Radial Can / SMD 0805"
        elif "RESISTOR" in type_up:
            return "SMD 0603/0805"
        elif "CONNECTOR" in type_up:
            return "2.54mm Header Strip / Port"
        return "Standard Footprint"
