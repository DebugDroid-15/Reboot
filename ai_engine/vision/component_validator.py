import cv2
import numpy as np

class ComponentValidator:
    def validate(self, image: np.ndarray, x: int, y: int, w: int, h: int, comp_type: str) -> float:
        """
        Returns visual_validation_score between 0.0 and 1.0.
        If validation strongly fails, it returns a very low score to kill the detection.
        """
        roi = image[y:y+h, x:x+w]
        if roi.size == 0:
            return 0.1
            
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        area = w * h
        img_area = image.shape[0] * image.shape[1]
        area_ratio = area / img_area if img_area > 0 else 0
        
        comp_type_upper = comp_type.upper()
        
        if "MCU" in comp_type_upper or "IC" in comp_type_upper or "CHIP" in comp_type_upper:
            # Check for large dark IC package and pin density
            if area_ratio < 0.01: # Too small to be an MCU
                return 0.1
            mean_val = np.mean(gray)
            # ICs are usually dark (black)
            color_score = 1.0 if mean_val < 80 else (80 / mean_val if mean_val > 0 else 1.0)
            
            # Edges for pins
            edges = cv2.Canny(gray, 50, 150)
            edge_density = np.sum(edges > 0) / area
            edge_score = min(1.0, edge_density * 5)
            
            return (color_score * 0.7) + (edge_score * 0.3)
            
        elif "CAPACITOR" in comp_type_upper or "CAP" in comp_type_upper:
            if area_ratio > 0.05: # Too big for a normal capacitor on this board
                return 0.2
            return 0.9 
            
        elif "LDO" in comp_type_upper or "REGULATOR" in comp_type_upper:
            if area_ratio > 0.05:
                return 0.2
            # LDO usually rectangular
            aspect = w / float(h) if h > 0 else 1.0
            if 0.3 < aspect < 3.0:
                return 0.9
            return 0.4
            
        # Default decent validation score for other components
        return 0.8
