import cv2
import numpy as np

class ComponentValidator:
    def validate(self, image: np.ndarray, x: int, y: int, w: int, h: int, comp_type: str) -> float:
        """
        Returns visual_validation_score between 0.0 and 1.0.
        Uses physical packaging, edge density, aspect ratio, and texture heuristics
        to reject YOLO hallucinations and text artifacts.
        """
        if image is None or image.size == 0:
            return 0.1
            
        img_h, img_w = image.shape[:2]
        x1 = max(0, x)
        y1 = max(0, y)
        x2 = min(img_w, x + w)
        y2 = min(img_h, y + h)
        
        roi = image[y1:y2, x1:x2]
        if roi.size == 0 or w <= 0 or h <= 0:
            return 0.1
            
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        area = float(w * h)
        img_area = float(img_h * img_w)
        area_ratio = area / img_area if img_area > 0 else 0.0
        aspect = float(w) / float(h)
        
        comp_type_upper = comp_type.upper()
        
        # 1. IC / MCU VALIDATION
        if any(k in comp_type_upper for k in ["MCU", "IC", "CHIP", "PROCESSOR"]):
            # Must occupy a reasonable area on the board
            if area_ratio < 0.003:  # Too tiny to be an active IC package
                return 0.15
            if area_ratio > 0.45:   # Too huge (likely captured entire board region)
                return 0.20
                
            mean_val = float(np.mean(gray))
            # Black epoxy package check: penalize pure white silkscreen text/copper planes
            color_score = 1.0 if mean_val < 95 else max(0.2, (120.0 / (mean_val + 1e-5)))
            
            # Pin perimeter edge density check
            edges = cv2.Canny(gray, 40, 140)
            edge_density = float(np.sum(edges > 0)) / area
            edge_score = min(1.0, edge_density * 4.5)
            
            # Rectangular or square aspect check for QFP/DIP/SOP
            aspect_score = 1.0 if (0.4 <= aspect <= 3.2) else 0.4
            
            return float((color_score * 0.45) + (edge_score * 0.35) + (aspect_score * 0.20))
            
        # 2. CAPACITOR VALIDATION
        elif any(k in comp_type_upper for k in ["CAPACITOR", "CAP"]):
            if area_ratio > 0.08:  # Capacitors shouldn't dominate board area
                return 0.25
            # SMD ceramic or electrolytic cylinders
            aspect_score = 1.0 if (0.35 <= aspect <= 2.8) else 0.5
            return float(0.85 * aspect_score)
            
        # 3. LDO / VOLTAGE REGULATOR VALIDATION
        elif any(k in comp_type_upper for k in ["LDO", "REGULATOR", "TRANSISTOR"]):
            if area_ratio > 0.06 or area_ratio < 0.001:
                return 0.20
            # SOT-223 or TO-220 aspect ratio
            aspect_score = 1.0 if (0.45 <= aspect <= 2.5) else 0.5
            mean_val = float(np.mean(gray))
            color_score = 1.0 if mean_val < 110 else 0.6
            return float((aspect_score * 0.6) + (color_score * 0.4))
            
        # 4. CONNECTOR / HEADER / PORT
        elif any(k in comp_type_upper for k in ["CONNECTOR", "HEADER", "PORT", "JACK"]):
            # Connectors are often elongated pin headers or metallic jacks
            if area_ratio < 0.002:
                return 0.3
            return 0.90
            
        # 5. RESISTOR / INDUCTOR
        elif any(k in comp_type_upper for k in ["RESISTOR", "INDUCTOR"]):
            if area_ratio > 0.04:  # Resistors are small SMDs
                return 0.25
            return 0.85
            
        # 6. OSCILLATOR / CLOCK CRYSTAL
        elif any(k in comp_type_upper for k in ["CLOCK", "CRYSTAL", "OSCILLATOR"]):
            # Metallic can or rectangular package
            aspect_score = 1.0 if (0.5 <= aspect <= 3.0) else 0.6
            return float(0.85 * aspect_score)
            
        # Default fallback for recognized classes
        return 0.80
