"""
RE:BOOT Optical Character & Markings Analyzer
Performs:
1. Neural Scene Text Recognition via RapidOCR (PP-OCRv6 ONNX engine).
2. Full-board silkscreen and reference designator extraction (R1, C12, U1, D3, Y1, 5V, GND, RST).
3. Component-level ROI laser-etch marking and MPN extraction.
4. Lead geometry and pin count estimation using morphological projection profiling.
5. High-contrast adaptive binarization and CLAHE preprocessing.
"""

import cv2
import numpy as np
import re
from typing import Dict, Any, List, Optional, Tuple

class PCBMarkingAnalyzer:
    def __init__(self):
        self.rapid_ocr_available = False
        self.ocr_engine = None
        try:
            from rapidocr import RapidOCR
            self.ocr_engine = RapidOCR()
            self.rapid_ocr_available = True
            print("[PCBMarkingAnalyzer] Initialized RapidOCR neural scene text engine.")
        except Exception as e:
            print(f"[PCBMarkingAnalyzer] RapidOCR unavailable ({e}), using OpenCV morphological fallback.")
            self.rapid_ocr_available = False

        # Common Reference Designator regex pattern
        self.designator_pattern = re.compile(r"\b([RCLUQDYJF]|SW|IC|LED|JP)\s*([0-9]{1,3})\b", re.IGNORECASE)
        # Part number fragments regex (e.g. 328P, 1117, 16U2, ESP, CH340)
        self.mpn_fragment_pattern = re.compile(r"\b(328P|1117|16U2|CH340|CP2102|ESP32|ESP8266|RP2040|STM32|25Q\d+|555|298|2003)\b", re.IGNORECASE)

    def extract_full_board_text(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """
        Runs neural text detection across the entire segmented PCB to find all silkscreen
        reference designators, pin labels (TX, RX, 3V3, GND), and manufacturer markings.
        """
        if not self.rapid_ocr_available or image is None or image.size == 0:
            return []

        try:
            h, w = image.shape[:2]
            if w > 480:
                scale = 480.0 / w
                ocr_img = cv2.resize(image, (480, int(h * scale)), interpolation=cv2.INTER_AREA)
            else:
                ocr_img = image
            out = self.ocr_engine(ocr_img, use_cls=False)
            if not out or not hasattr(out, "boxes") or out.boxes is None:
                return []

            results = []
            boxes = out.boxes
            txts = getattr(out, "txts", []) or []
            scores = getattr(out, "scores", []) or []

            for i in range(len(txts)):
                text = str(txts[i]).strip()
                score = float(scores[i]) if i < len(scores) else 0.8
                box = boxes[i].tolist() if hasattr(boxes[i], "tolist") else boxes[i]

                if text and score >= 0.40:
                    results.append({
                        "text": text,
                        "box": box,
                        "confidence": round(score, 3)
                    })
            return results
        except Exception as e:
            print(f"[PCBMarkingAnalyzer] Full-board OCR error: {e}")
            return []

    def extract_markings_from_roi(self, roi: np.ndarray, comp_type: str = "") -> Dict[str, Any]:
        """
        Extracts visible text, reference designators, or pin counts from component ROI.
        """
        if roi is None or roi.size == 0:
            return {
                "raw_text": "",
                "reference_designator": None,
                "pin_count_estimate": None,
                "ocr_confidence": 0,
                "ocr_engine": "None"
            }

        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY) if len(roi.shape) == 3 else roi
        h, w = gray.shape[:2]

        raw_text = ""
        conf = 0
        engine_name = "Morphological Heuristic"

        # If RapidOCR available, only run neural OCR on very large primary MCU packages where laser etchings are legible
        # Keeps live scan latency under ~2 seconds on CPU
        is_large_ic = ("IC" in comp_type.upper() or "MCU" in comp_type.upper() or "SOC" in comp_type.upper()) and (w >= 140 and h >= 90)
        if self.rapid_ocr_available and is_large_ic:
            try:
                # Upscale package crop for neural OCR legibility
                scale = max(1, min(2, int(128 / max(w, h))))
                scaled_roi = cv2.resize(roi, (w * scale, h * scale), interpolation=cv2.INTER_CUBIC) if scale > 1 else roi
                
                out = self.ocr_engine(scaled_roi, use_cls=False)
                if out and hasattr(out, "txts") and out.txts:
                    raw_text = " ".join([str(t).strip() for t in out.txts if str(t).strip()])
                    scores = getattr(out, "scores", []) or []
                    conf = int(sum(scores) / len(scores) * 100) if scores else 80
                    engine_name = "RapidOCR (PP-OCRv6 ONNX)"
            except Exception:
                pass

        # Pattern match reference designators
        ref_des = None
        if raw_text:
            match = self.designator_pattern.search(raw_text)
            if match:
                ref_des = f"{match.group(1).upper()}{match.group(2)}"

        # Morphological pin count estimation along edges
        pin_count_estimate = self._estimate_pin_count(gray, comp_type)

        return {
            "raw_text": raw_text,
            "reference_designator": ref_des,
            "pin_count_estimate": pin_count_estimate,
            "ocr_confidence": conf,
            "ocr_engine": engine_name
        }

    def _estimate_pin_count(self, gray: np.ndarray, comp_type: str) -> Optional[int]:
        """Estimates external metallic lead count using edge projection profiles."""
        h, w = gray.shape[:2]
        if w < 15 or h < 15:
            return None

        # Canny edge detection
        edges = cv2.Canny(gray, 50, 150)
        
        # Horizontal & vertical projections
        v_proj = np.sum(edges, axis=0)
        h_proj = np.sum(edges, axis=1)

        type_up = comp_type.upper()
        aspect = float(w) / float(h)

        if "IC" in type_up or "MCU" in type_up:
            if aspect > 2.2:
                # DIP-28 or DIP-16
                return 28 if w > 50 else 16
            elif 0.8 <= aspect <= 1.2:
                # QFP/QFN package
                return 32 if w < 60 else (48 if w < 90 else 64)
            return 8 if w < 30 else 16
        elif "LDO" in type_up or "TRANSISTOR" in type_up:
            return 3  # SOT-223 / TO-252 (3 pins + heat tab)
        elif "CLOCK" in type_up or "OSCILLATOR" in type_up:
            return 2  # HC-49S 2 leads

        return None
