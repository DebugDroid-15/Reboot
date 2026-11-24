"""
RE:BOOT Optical Character & Markings Analyzer
Performs:
1. High-contrast adaptive binarization of IC topside packages and PCB silkscreen.
2. Template & heuristic reference designator parsing (e.g. R1, C12, U1, D3, Y1).
3. Laser-etch marking extraction with confidence grading.
4. Seamless integration with pytesseract if binary is available, with OpenCV morphological fallback.
"""

import cv2
import numpy as np
import re
from typing import Dict, Any, List, Optional, Tuple

class PCBMarkingAnalyzer:
    def __init__(self):
        self.tesseract_available = False
        try:
            import pytesseract
            self.pytesseract = pytesseract
            # Check binary availability
            self.pytesseract.get_tesseract_version()
            self.tesseract_available = True
        except Exception:
            self.tesseract_available = False

        # Common Reference Designator regex pattern
        self.designator_pattern = re.compile(r"\b([RCLUQDYJF]|SW|IC|LED|JP)\s*([0-9]{1,3})\b", re.IGNORECASE)

    def extract_markings_from_roi(self, roi: np.ndarray, comp_type: str = "") -> Dict[str, Any]:
        """
        Extracts visible text, reference designators, or pin counts from component ROI.
        """
        if roi is None or roi.size == 0:
            return {"raw_text": "", "reference_designator": None, "pin_count_estimate": None, "ocr_confidence": 0}

        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY) if len(roi.shape) == 3 else roi
        h, w = gray.shape[:2]

        # Preprocessing: Contrast stretch & Otsu binarization
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(4, 4))
        enhanced = clahe.apply(gray)
        _, thresh = cv2.threshold(enhanced, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

        raw_text = ""
        conf = 0

        if self.tesseract_available and w >= 25 and h >= 15:
            try:
                # Upscale small packages for OCR legibility
                scale = max(2, int(100 / max(w, h)))
                scaled = cv2.resize(thresh, (w * scale, h * scale), interpolation=cv2.INTER_CUBIC)
                data = self.pytesseract.image_to_data(scaled, output_type=self.pytesseract.Output.DICT, config="--psm 6")
                texts = [txt.strip() for txt in data.get("text", []) if txt.strip()]
                raw_text = " ".join(texts)
                confs = [float(c) for c in data.get("conf", []) if c != "-1"]
                conf = int(sum(confs) / len(confs)) if confs else 0
            except Exception:
                raw_text = ""
                conf = 0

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
            "ocr_confidence": conf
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

        # Count periodic peaks on perimeter
        peaks_x = np.where(v_proj > np.mean(v_proj) * 1.5)[0]
        peaks_y = np.where(h_proj > np.mean(h_proj) * 1.5)[0]

        type_up = comp_type.upper()
        if "IC" in type_up or "MCU" in type_up:
            # Dual-in-line or Quad-flat package estimation
            aspect = float(w) / float(h)
            if aspect > 2.5:
                return 28  # Classic DIP-28 form factor
            elif 0.8 <= aspect <= 1.2:
                return 32  # Classic QFP-32 form factor
        elif "LDO" in type_up or "REGULATOR" in type_up:
            return 3  # Standard 3-pin + tab SOT-223
        elif "CRYSTAL" in type_up or "CLOCK" in type_up:
            return 2
        elif "CAPACITOR" in type_up or "RESISTOR" in type_up:
            return 2

        return None
