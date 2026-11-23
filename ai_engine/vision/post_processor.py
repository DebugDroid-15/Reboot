import cv2
import numpy as np
from typing import Dict, Any

class PostProcessor:
    def __init__(self):
        pass

    def apply_nms(self, boxes: list, scores: list, iou_threshold: float = 0.45) -> list:
        if len(boxes) == 0:
            return []
        
        boxes_np = np.array(boxes)
        scores_np = np.array(scores)
        
        # Format for cv2 NMS is expected to be [x, y, w, h] (top-left) if integer, but we can use torchvision or just simple NMS
        # Using cv2.dnn.NMSBoxes
        # convert boxes to list of [x, y, w, h]
        cv2_boxes = []
        for b in boxes:
            cv2_boxes.append([int(b[0]), int(b[1]), int(b[2]-b[0]), int(b[3]-b[1])])
            
        indices = cv2.dnn.NMSBoxes(cv2_boxes, scores, score_threshold=0.0, nms_threshold=iou_threshold)
        if len(indices) > 0:
            return indices.flatten().tolist()
        return []

    def refine_component_position(self, image: np.ndarray, x1: int, y1: int, x2: int, y2: int, comp_type: str) -> tuple:
        """
        Task 3: Component Position Refinement
        Searches inside bounding region (edge density, contour, dark IC package, silkscreen boundaries)
        to adjust bounding box to actual component boundaries.
        """
        # Crop region
        h, w = image.shape[:2]
        x1 = max(0, x1 - 10)
        y1 = max(0, y1 - 10)
        x2 = min(w, x2 + 10)
        y2 = min(h, y2 + 10)
        
        roi = image[y1:y2, x1:x2]
        if roi.size == 0:
            return x1, y1, x2, y2

        # Basic contour finding on edges
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        
        if comp_type == "MCU":
            # Search for dark IC package
            _, thresh = cv2.threshold(gray, 50, 255, cv2.THRESH_BINARY_INV)
        else:
            # Edge density
            edges = cv2.Canny(gray, 50, 150)
            thresh = edges

        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # Find largest contour in ROI
            largest_contour = max(contours, key=cv2.contourArea)
            rx, ry, rw, rh = cv2.boundingRect(largest_contour)
            # Map back to original image
            new_x1 = x1 + rx
            new_y1 = y1 + ry
            new_x2 = new_x1 + rw
            new_y2 = new_y1 + rh
            
            # Sanity check: don't shrink too much
            if (new_x2 - new_x1) * (new_y2 - new_y1) > 0.3 * (x2 - x1) * (y2 - y1):
                return new_x1, new_y1, new_x2, new_y2
                
        return x1, y1, x2, y2

    def validate_component(self, w: int, h: int, comp_type: str) -> bool:
        """
        Task 4: Component Type Validation
        Reject impossible detections based on shape/size.
        """
        aspect_ratio = w / float(h) if h > 0 else 0
        
        if comp_type == "MCU":
            # Rectangular/Square shape, generally large
            if aspect_ratio < 0.5 or aspect_ratio > 2.0:
                return False
        elif comp_type == "Capacitor":
            # Repeated pattern / cylindrical/rectangular
            pass
        elif comp_type == "Crystal":
            # Metallic rectangular package
            if aspect_ratio < 0.2 or aspect_ratio > 5.0:
                return False
                
        return True
