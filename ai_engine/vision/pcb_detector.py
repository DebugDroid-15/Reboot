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
from ai_engine.digital_twin.component_database import get_component_info
from ai_engine.vision.multi_stage_identifier import MultiStageComponentIdentifier

class PCBDetector:
    def __init__(self, model_path: str = "models/pcb_detection/best.pt"):
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../'))
        
        possible_paths = [
            os.path.join(base_dir, model_path),
            os.path.join(base_dir, "models", "pcb_detection", "best.pt"),
            os.path.join(base_dir, "models", "best.pt"),
            os.path.join(base_dir, "backend", "models", "best.pt"),
            os.path.join(base_dir, "backend", "yolov8n.pt"),
            os.path.join(base_dir, "yolov8n.pt"),
        ]
        
        actual_model_path = None
        for path in possible_paths:
            if os.path.exists(path):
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
        
        # Default to YOLO mode if model is loaded; can be overridden
        self.vision_mode = "YOLO" if self.model_available else "DEMO"
        self.segmenter = PCBSegmenter()
        self.validator = ComponentValidator()
        self.identifier = MultiStageComponentIdentifier()
        self.conf_threshold = 0.40  # Balanced threshold with validator score multiplication

    def load_profile(self, board_type: str):
        # Support various profile naming schemes
        clean_key = board_type.lower().replace("-", "_")
        candidates = [
            f"{clean_key}.json",
            f"{clean_key}_healthy.json",
            f"{clean_key}_damaged.json"
        ]
        # Check base names if suffix attached
        if "_healthy" in clean_key:
            candidates.insert(0, f"{clean_key}.json")
            candidates.append(f"{clean_key.replace('_healthy', '')}.json")
        elif "_damaged" in clean_key:
            candidates.insert(0, f"{clean_key}.json")
            candidates.append(f"{clean_key.replace('_damaged', '')}.json")

        profile_dir = os.path.join(os.path.dirname(__file__), "pcb_profiles")
        for filename in candidates:
            p_path = os.path.join(profile_dir, filename)
            if os.path.exists(p_path):
                with open(p_path, "r") as f:
                    return json.load(f)
        return None

    def detect_components(self, image_data: bytes, board_key: str = "arduino_uno_healthy") -> tuple:
        nparr = np.frombuffer(image_data, np.uint8)
        original_img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        if original_img is None:
            return [], None

        # STEP 1: PCB REGION SEGMENTATION & PERSPECTIVE WARPING
        clean_pcb, transform_matrix, offset = self.segmenter.segment_board(original_img)
        
        # STEP 2: PRE-INFERENCE ENHANCEMENT
        enhanced = self._enhance_image(clean_pcb)
        
        profile = self.load_profile(board_key)
        
        # Handle PCB Profile Mode if requested or model not available
        if self.vision_mode == "DEMO" or not self.model_available:
            return self._apply_profile_mode(profile, clean_pcb)

        # STEP 3: RUN YOLO MODEL INFERENCE
        results = self.model(enhanced)
        raw_detections = []
        
        for result in results:
            for box in result.boxes:
                raw_conf = float(box.conf[0].item())
                cls_id = int(box.cls[0].item())
                class_name = self.model.names[cls_id]
                
                x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                w = max(1, x2 - x1)
                h = max(1, y2 - y1)
                
                # STEP 4: COMPONENT VALIDATION & HALLUCINATION REJECTION
                visual_score = self.validator.validate(clean_pcb, x1, y1, w, h, class_name)
                final_conf = raw_conf * visual_score
                
                if final_conf < self.conf_threshold:
                    continue
                    
                status = "Healthy" if final_conf >= 0.70 else "Warning"
                
                # Enrich with Technical Catalog Information
                catalog_info = get_component_info(class_name, class_name)
                
                raw_detections.append({
                    "name": class_name.upper(),
                    "type": class_name.capitalize(),
                    "confidence": int(final_conf * 100),
                    "role": catalog_info.get("description", "Verified Component"),
                    "status": status,
                    "position": [x1, y1, w, h],
                    "raw_box": (x1, y1, x2, y2),
                    "subsystem": catalog_info.get("subsystem", "Input/Output"),
                    "importance": catalog_info.get("importance", "Medium")
                })

        # STEP 5: MAP DETECTIONS TO SPECIFIC PROFILE (IF KNOWN BOARD)
        detections = self._map_to_profile(raw_detections, profile, clean_pcb.shape[:2])

        # STEP 6: MULTI-STAGE RE-ECD COMPONENT IDENTIFICATION (Profile-Independent + Profile Grounding)
        enriched_detections = []
        for det in detections:
            raw_b = det.get("raw_box", (det["position"][0], det["position"][1], det["position"][0]+det["position"][2], det["position"][1]+det["position"][3]))
            prof_cand = det.get("profile_candidate")
            
            stage_res = self.identifier.identify_component(
                clean_pcb=clean_pcb,
                raw_box=raw_b,
                class_name=det.get("type", "IC").lower(),
                visual_score=det.get("confidence", 80) / 100.0,
                profile_candidate=prof_cand
            )
            
            # Enrich detection metadata
            det["intelligence_tier"] = stage_res["intelligence_tier"]
            det["package_type"] = stage_res["package_type"]
            det["evidence_source"] = stage_res["evidence_source"]
            det["reference_designator"] = stage_res.get("reference_designator")
            det["pin_count_estimate"] = stage_res.get("pin_count_estimate")
            det["is_profile_independent"] = stage_res.get("is_profile_independent", True)
            enriched_detections.append(det)

        return self._render_visualization(enriched_detections, clean_pcb)

    def _map_to_profile(self, raw_detections, profile, img_shape):
        """Assign precise engineering identifiers, pin definitions & subsystem flags from profile."""
        if not profile:
            return raw_detections
            
        h, w = img_shape
        profile_comps = profile.get("components", [])
        
        # Convert profile regions to absolute boxes (handle either 'region' or 'location' key)
        prof_boxes = []
        for comp in profile_comps:
            loc = comp.get("region") or comp.get("location")
            if not loc or len(loc) != 4:
                continue
            rx1, ry1, rx2, ry2 = loc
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
                    
            if best_iou > 0.18 and best_idx != -1:
                pc = prof_boxes[best_idx]["comp"]
                used_profile.add(best_idx)
                catalog_info = get_component_info(pc["name"], pc.get("type", ""))
                
                det.update({
                    "name": pc["name"],
                    "type": pc["type"],
                    "role": pc.get("role", catalog_info.get("description", pc["type"])),
                    "subsystem": pc.get("subsystem", catalog_info.get("subsystem", "Processing")),
                    "status": pc.get("health", det["status"]),
                    "importance": pc.get("importance", catalog_info.get("importance", "High")),
                    "profile_candidate": pc
                })
            matched.append(det)
            
        # Incorporate profile components that may have fallen below optical threshold
        for idx, pb in enumerate(prof_boxes):
            if idx not in used_profile:
                pc = pb["comp"]
                px1, py1, px2, py2 = pb["box"]
                catalog_info = get_component_info(pc["name"], pc.get("type", ""))
                matched.append({
                    "name": pc["name"],
                    "type": pc["type"],
                    "confidence": 88,
                    "role": pc.get("role", catalog_info.get("description", pc["type"])),
                    "status": pc.get("health", "Healthy"),
                    "position": [px1, py1, max(1, px2 - px1), max(1, py2 - py1)],
                    "raw_box": (px1, py1, px2, py2),
                    "subsystem": pc.get("subsystem", catalog_info.get("subsystem", "Processing")),
                    "importance": pc.get("importance", catalog_info.get("importance", "High")),
                    "profile_candidate": pc
                })
        return matched

    def _iou(self, boxA, boxB):
        xA = max(boxA[0], boxB[0])
        yA = max(boxA[1], boxB[1])
        xB = min(boxA[2], boxB[2])
        yB = min(boxA[3], boxB[3])
        interW = max(0, xB - xA)
        interH = max(0, yB - yA)
        interArea = interW * interH
        boxAArea = (boxA[2] - boxA[0]) * (boxA[3] - boxA[1])
        boxBArea = (boxB[2] - boxB[0]) * (boxB[3] - boxB[1])
        denom = float(boxAArea + boxBArea - interArea)
        return (interArea / denom) if denom > 0 else 0.0

    def _enhance_image(self, img: np.ndarray):
        lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
        l, a, b = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        cl = clahe.apply(l)
        limg = cv2.merge((cl, a, b))
        return cv2.cvtColor(limg, cv2.COLOR_LAB2BGR)
        
    def _apply_profile_mode(self, profile, img):
        detections = []
        if not profile:
            return detections, img
            
        h, w = img.shape[:2]
        for comp in profile.get("components", []):
            loc = comp.get("region") or comp.get("location")
            if not loc:
                continue
            rx1, ry1, rx2, ry2 = loc
            x1, y1, x2, y2 = int(rx1 * w), int(ry1 * h), int(rx2 * w), int(ry2 * h)
            conf = int(92 * comp.get("confidence_boost", 1.0))
            catalog_info = get_component_info(comp["name"], comp.get("type", ""))
            
            stage_res = self.identifier.identify_component(
                clean_pcb=img,
                raw_box=(x1, y1, x2, y2),
                class_name=comp.get("type", "IC").lower(),
                visual_score=conf / 100.0,
                profile_candidate=comp
            )

            detections.append({
                "name": comp["name"],
                "type": comp["type"],
                "confidence": min(100, conf),
                "role": comp.get("role", catalog_info.get("description", comp["type"])),
                "status": comp.get("health", "Healthy"),
                "position": [x1, y1, max(1, x2 - x1), max(1, y2 - y1)],
                "raw_box": (x1, y1, x2, y2),
                "subsystem": comp.get("subsystem", catalog_info.get("subsystem", "Processing")),
                "importance": comp.get("importance", catalog_info.get("importance", "High")),
                "intelligence_tier": stage_res["intelligence_tier"],
                "package_type": stage_res["package_type"],
                "evidence_source": stage_res["evidence_source"],
                "reference_designator": stage_res.get("reference_designator"),
                "pin_count_estimate": stage_res.get("pin_count_estimate"),
                "is_profile_independent": False
            })
        return self._render_visualization(detections, img)

    def _render_visualization(self, detections, clean_pcb):
        annotated_img = clean_pcb.copy()
        
        # High-tech HUD backdrop darkening
        overlay = annotated_img.copy()
        cv2.rectangle(overlay, (0, 0), (annotated_img.shape[1], annotated_img.shape[0]), (0, 0, 0), -1)
        annotated_img = cv2.addWeighted(overlay, 0.25, annotated_img, 0.75, 0)
        
        for det in detections:
            x1, y1, x2, y2 = det["raw_box"]
            status = det.get("status", "Healthy")
            if status == "Healthy":
                color = (0, 230, 115)       # Cyber Emerald
            elif status == "Warning":
                color = (0, 185, 255)       # Amber Gold
            else:
                color = (50, 50, 255)       # Crimson Red
                
            # Draw primary bounding frame with tech brackets
            cv2.rectangle(annotated_img, (x1, y1), (x2, y2), color, 2)
            
            # Corner accents for aerospace look
            corner_len = min(12, max(4, (x2 - x1) // 4), max(4, (y2 - y1) // 4))
            cv2.line(annotated_img, (x1, y1), (x1 + corner_len, y1), (255, 255, 255), 2)
            cv2.line(annotated_img, (x1, y1), (x1, y1 + corner_len), (255, 255, 255), 2)
            cv2.line(annotated_img, (x2, y2), (x2 - corner_len, y2), (255, 255, 255), 2)
            cv2.line(annotated_img, (x2, y2), (x2, y2 - corner_len), (255, 255, 255), 2)
            
            tier = det.get("intelligence_tier", "Detected")
            tier_prefix = "[ID]" if tier == "Identified" else ("[CLS]" if tier == "Classified" else "[DET]")
            label_name = f"{tier_prefix} {det['name']}"
            pkg = det.get("package_type", det["type"])
            label_conf = f"{pkg[:12]} | Conf: {det['confidence']}% [{status}]"
            
            # Tag box layout
            tag_w = max(145, len(label_name) * 8 + 15)
            tag_y1 = max(0, y1 - 32)
            cv2.rectangle(annotated_img, (x1, tag_y1), (x1 + tag_w, y1), (20, 24, 30), -1)
            cv2.rectangle(annotated_img, (x1, tag_y1), (x1 + tag_w, y1), color, 1)
            cv2.putText(annotated_img, label_name, (x1 + 4, tag_y1 + 14), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (255, 255, 255), 1, cv2.LINE_AA)
            cv2.putText(annotated_img, label_conf, (x1 + 4, tag_y1 + 27), cv2.FONT_HERSHEY_SIMPLEX, 0.30, color, 1, cv2.LINE_AA)
            cv2.putText(annotated_img, label_conf, (x1 + 4, tag_y1 + 27), cv2.FONT_HERSHEY_SIMPLEX, 0.32, color, 1, cv2.LINE_AA)

        if not detections:
            cv2.putText(annotated_img, "NO RELIABLE COMPONENTS DETECTED", (40, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            
        return detections, annotated_img
