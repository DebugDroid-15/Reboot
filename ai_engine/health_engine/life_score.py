from typing import List, Dict, Any

class HealthAnalyzer:
    def calculate_vitals(self, detections: List[Dict[str, Any]]) -> dict:
        total_components = len(detections)
        if total_components == 0:
            return {
                "lifeIndex": 0,
                "vitals": [
                    {"name": "Power Stability", "score": 0},
                    {"name": "Processing Core", "score": 0},
                    {"name": "Communication", "score": 0},
                    {"name": "Physical Integrity", "score": 0}
                ],
                "subsystems": []
            }
            
        subsystems_map = {
            "Power Subsystem": {"status": "Healthy", "components": []},
            "Processing Subsystem": {"status": "Healthy", "components": []},
            "Communication Subsystem": {"status": "Healthy", "components": []},
            "Input/Output Subsystem": {"status": "Healthy", "components": []},
            "Passive/Other": {"status": "Healthy", "components": []}
        }
        
        healthy_count = 0
        warning_count = 0
        critical_count = 0
        
        for det in detections:
            status = det["status"]
            name = det["name"]
            role = det.get("role", "Component")
            
            if status == "Healthy":
                healthy_count += 1
            elif status == "Warning":
                warning_count += 1
            else:
                critical_count += 1
                
            # Assign to subsystem
            role_upper = role.upper()
            if "POWER" in role_upper or "REGULATOR" in role_upper:
                sub_key = "Power Subsystem"
            elif "PROCESSING" in role_upper or "MCU" in role_upper or "TIMING" in role_upper:
                sub_key = "Processing Subsystem"
            elif "COMMUNICATION" in role_upper or "USB" in role_upper:
                sub_key = "Communication Subsystem"
            elif "I/O" in role_upper or "CONNECTOR" in role_upper:
                sub_key = "Input/Output Subsystem"
            else:
                sub_key = "Passive/Other"
                
            subsystems_map[sub_key]["components"].append(name)
            if status == "Warning" and subsystems_map[sub_key]["status"] == "Healthy":
                subsystems_map[sub_key]["status"] = "Warning"
            elif status == "Critical":
                subsystems_map[sub_key]["status"] = "Critical"

        subsystems = []
        for k, v in subsystems_map.items():
            if v["components"]:
                subsystems.append({"name": k, "status": v["status"], "components": v["components"]})
                
        # Calculate Life Index (0-100) with realistic ranges
        base_score = 95
        penalty = (warning_count * 15) + (critical_count * 30)
        life_index = max(0, min(95, base_score - penalty))
        
        # Calculate Vitals with realistic caps
        def vital_score(sub_status):
            if sub_status == "Healthy":
                return 95
            elif sub_status == "Warning":
                return 70
            else:
                return 30
        vitals = [
            {"name": "Power Stability", "score": vital_score(subsystems_map["Power Subsystem"]["status"])},
            {"name": "Processing Core", "score": vital_score(subsystems_map["Processing Subsystem"]["status"])},
            {"name": "Communication", "score": vital_score(subsystems_map["Communication Subsystem"]["status"])},
            {"name": "Physical Integrity", "score": min(95, int((healthy_count / total_components) * 95))}
        ]
        
        return {
            "lifeIndex": life_index,
            "vitals": vitals,
            "subsystems": subsystems
        }