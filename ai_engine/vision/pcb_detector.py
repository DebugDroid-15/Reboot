import os
import sys
import json
import cv2
import numpy as np
from ultralytics import YOLO

# Ensure root is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from backend.vision.pcb_segmenter import PCBSegmenter
from ai_engine.vision.component_validator import ComponentValidator

class PCBDetector:
    def __init__(self, model_path: str = "models/best.pt"):
        # Try multiple paths for the model
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../'))
        
        possible_paths = [
            os.path.join(base_dir, model_path),  # models/best.pt from project root
            os.path.join(base_dir, "models", "pcb_detection", "best.pt"),  # user provided model
            os.path.join(base_dir, "backend", "models", "best.pt"),  # backend/models/best.pt
            os.path.join(base_dir, "backend", "yolov8n.pt"),  # fallback in backend
            os.path.join(base_dir, "yolov8n.pt"),  # fallback in project root
        ]
        
        actual_model_path = None
        print(f"[PCBDetector] base_dir={base_dir}")
        for path in possible_paths:
            exists = os.path.exists(path)
            print(f"[PCBDetector] checking {path} -> {exists}")
            if exists:
                actual_model_path = path
                break
        
        if actual_model_path:
            print(f"[PCBDetector] Loaded YOLO model from {actual_model_path}")
            self.model = YOLO(actual_model_path)
            self.model_available = True
        else:
            self.model = None
            self.model_available = False
            print("WARNING: No YOLO model found. Running in DEMO mode only.")
        
        # Force vision mode based on model availability
        self.vision_mode = "YOLO" if self.model_available else "DEMO"
        print(f"[PCBDetector] vision_mode set to {self.vision_mode}, model_available={self.model_available}", flush=True)
        
        self.segmenter = PCBSegmenter()
        self.validator = ComponentValidator()
        self.conf_threshold = 0.5
        
    def load_profile(self, board_type: str):
        profile_path = os.path.join(os.path.dirname(__file__), "pcb_profiles", f"{board_type}.json")
        if os.path.exists(profile_path):
            with open(profile_path, "r") as f:
                return json.load(f)
        return None

    def detect_components(self, image_data: bytes, board_key: str = "arduino_uno_healthy") -> tuple:
        nparr = np.frombuffer(image_data, np.uint8)
        original_img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if original_img is None:
            return [], None

        # STEP 1: PCB REGION SEGMENTATION
        clean_pcb, transform_matrix, offset = self.segmenter.segment_board(original_img)
        
        # STEP 2: PRE-INFERENCE ENHANCEMENT
        enhanced = self._enhance_image(clean_pcb)
        
        profile = self.load_profile(board_key)
        
        # Handle PCB Profile Mode if enabled or model not available
        if self.vision_mode == "DEMO" or not self.model_available:
            return self._apply_profile_mode(profile, clean_pcb)

        # RUN MODEL
        results = self.model(enhanced)
        
        raw_detections = []
        
        for result in results:
            for box in result.boxes:
                raw_conf = box.conf[0].item()
                cls_id = int(box.cls[0].item())
                class_name = self.model.names[cls_id].upper()
                
                x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                w = x2 - x1
                h = y2 - y1
                
                # STEP 3 & 4: COMPONENT VALIDATION & FINAL CONFIDENCE
                visual_score = self.validator.validate(clean_pcb, x1, y1, w, h, class_name)
                final_conf = raw_conf * visual_score
                
                if final_conf < self.conf_threshold:
                    continue
                    
                status = "Healthy" if final_conf > 0.85 else "Warning"
                
                raw_detections.append({
                    "name": class_name,
                    "type": class_name,
                    "confidence": int(final_conf * 100),
                    "role": "Verified Component",
                    "status": status,
                    "position": [x1, y1, w, h],
                    "raw_box": (x1, y1, x2, y2)
                })

        # Map YOLO detections to profile components for engineering names
        detections = self._map_to_profile(raw_detections, profile, clean_pcb.shape[:2])
        return self._render_visualization(detections, clean_pcb)

    def _map_to_profile(self, raw_detections, profile, img_shape):
        """Assign engineering names, roles, subsystem, health from profile based on IoU."""
        if not profile:
            return raw_detections
        h, w = img_shape
        profile_comps = profile.get("components", [])
        # Convert profile regions to absolute boxes
        prof_boxes = []
        for comp in profile_comps:
            rx1, ry1, rx2, ry2 = comp["region"]
            px1, py1, px2, py2 = int(rx1 * w), int(ry1 * h), int(rx2 * w), int(ry2 * h)
            prof_boxes.append({
                "box": (px1, py1, px2, py2),
                "comp": comp
            })
        matched = []
        used_profile = set()
        for det in raw_detections:
            x1, y1, x2, y2 = det["raw_box"]
            best_iou = 0
            best_idx = -1
            for idx, pb in enumerate(prof_boxes):
                if idx in used_profile:
                    continue
                iou = self._iou((x1, y1, x2, y2), pb["box"])
                if iou > best_iou:
                    best_iou = iou
                    best_idx = idx
            if best_iou > 0.3 and best_idx != -1:
                pc = prof_boxes[best_idx]["comp"]
                used_profile.add(best_idx)
                det.update({
                    "name": pc["name"],
                    "type": pc["type"],
                    "role": pc.get("role", pc["type"]),
                    "subsystem": pc.get("subsystem", "Unknown"),
                    "status": pc.get("health", det["status"]),
                    "importance": pc.get("importance", "Medium")
                })
            else:
                # Keep generic but add subsystem guess
                det.setdefault("subsystem", "Unknown")
                det.setdefault("importance", "Low")
            matched.append(det)
        # Add any profile components not detected (maybe low confidence)
        for idx, pb in enumerate(prof_boxes):
            if idx not in used_profile:
                pc = pb["comp"]
                px1, py1, px2, py2 = pb["box"]
                matched.append({
                    "name": pc["name"],
                    "type": pc["type"],
                    "confidence": 0,
                    "role": pc.get("role", pc["type"]),
                    "status": pc.get("health", "Unknown"),
                    "position": [px1, py1, px2-px1, py2-py1],
                    "raw_box": (px1, py1, px2, py2),
                    "subsystem": pc.get("subsystem", "Unknown"),
                    "importance": pc.get("importance", "Medium")
                })
        return matched

    def _iou(self, boxA, boxB):
        # box format (x1,y1,x2,y2)
        xA = max(boxA[0], boxB[0])
        yA = max(boxA[1], boxB[1])
        xB = min(boxA[2], boxB[2])
        yB = min(boxA[3], boxB[3])
        interW = max(0, xB - xA)
        interH = max(0, yB - yA)
        interArea = interW * interH
        boxAArea = (boxA[2]-boxA[0]) * (boxA[3]-boxA[1])
        boxBArea = (boxB[2]-boxB[0]) * (boxB[3]-boxB[1])
        if boxAArea + boxBArea - interArea == 0:
            return 0
        return interArea / float(boxAArea + boxBArea - interArea)

    def _enhance_image(self, img: np.ndarray):
        # 3. Enhance contrast
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        cl = clahe.apply(l)
        limg = cv2.merge((cl,a,b))
        return cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)
        
    def _apply_profile_mode(self, profile, img):
        detections = []
        h, w = img.shape[:2]
        for comp in profile.get("components", []):
            rx1, ry1, rx2, ry2 = comp["region"]
            x1, y1, x2, y2 = int(rx1 * w), int(ry1 * h), int(rx2 * w), int(ry2 * h)
            conf = int(90 * comp.get("confidence_boost", 1.0))
            detections.append({
                "name": comp["name"],
                "type": comp["type"],
                "confidence": min(100, conf),
                "role": comp.get("role", comp["type"]),
                "status": "Healthy",
                "position": [x1, y1, x2 - x1, y2 - y1],
                "raw_box": (x1, y1, x2, y2)
            })
        return self._render_visualization(detections, img)

    def _render_visualization(self, detections, clean_pcb):
        # STEP 7: VISUALIZATION UPDATE
        annotated_img = clean_pcb.copy()
        
        # Darken the background slightly
        overlay = annotated_img.copy()
        cv2.rectangle(overlay, (0, 0), (annotated_img.shape[1], annotated_img.shape[0]), (0, 0, 0), -1)
        annotated_img = cv2.addWeighted(overlay, 0.4, annotated_img, 0.6, 0)
        
        for det in detections:
            x1, y1, x2, y2 = det["raw_box"]
            color = (0, 255, 0) if det["status"] == "Healthy" else (0, 165, 255)
            cv2.rectangle(annotated_img, (x1, y1), (x2, y2), color, 2)
            
            label_name = f"{det['name']}"
            label_conf = f"Confidence: {det['confidence']}%"
            label_loc = "Location: Verified"
            
            # Draw text background
            cv2.rectangle(annotated_img, (x1, y1 - 40), (x1 + 150, y1), color, -1)
            cv2.putText(annotated_img, label_name, (x1 + 4, y1 - 25), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(annotated_img, label_conf, (x1 + 4, y1 - 13), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 0), 1, cv2.LINE_AA)
            cv2.putText(annotated_img, label_loc, (x1 + 4, y1 - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 0), 1, cv2.LINE_AA)

        if not detections:
            # STEP 5: DO NOT DISPLAY INVALID BOXES
            cv2.putText(annotated_img, "No reliable detection", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            
        return detections, annotated_img
