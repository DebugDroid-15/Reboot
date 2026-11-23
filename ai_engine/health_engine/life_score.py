from typing import List, Dict, Any
from ai_engine.digital_twin.component_database import get_component_info

class HealthAnalyzer:
    """
    Computes component-aware, weighted vitals and the Electronic Life Index (ELI).
    Critical components (MCU, Power Regulators) have higher architectural weight
    than non-critical components (decoupling passives, status LEDs).
    """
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
            "Power Subsystem": {"status": "Healthy", "components": [], "critical_penalties": 0, "warning_penalties": 0, "total": 0},
            "Processing Subsystem": {"status": "Healthy", "components": [], "critical_penalties": 0, "warning_penalties": 0, "total": 0},
            "Communication Subsystem": {"status": "Healthy", "components": [], "critical_penalties": 0, "warning_penalties": 0, "total": 0},
            "Input/Output Subsystem": {"status": "Healthy", "components": [], "critical_penalties": 0, "warning_penalties": 0, "total": 0},
            "Passive & Protection": {"status": "Healthy", "components": [], "critical_penalties": 0, "warning_penalties": 0, "total": 0}
        }
        
        healthy_count = 0
        warning_count = 0
        critical_count = 0
        total_importance_weight = 0
        accumulated_health_weight = 0
        
        for det in detections:
            status = det.get("status", "Healthy")
            name = det.get("name", "Unknown")
            role = det.get("role", "Component")
            comp_type = det.get("type", "")
            
            # Retrieve knowledge specs
            info = get_component_info(name, comp_type)
            subsystem_hint = det.get("subsystem") or info.get("subsystem", "Passive & Protection")
            importance = det.get("importance") or info.get("importance", "Medium")
            
            # Map importance to weight
            weight = 4 if importance == "Critical" else (2.5 if importance == "High" else 1.0)
            total_importance_weight += weight
            
            if status == "Healthy":
                healthy_count += 1
                accumulated_health_weight += (weight * 1.0)
            elif status == "Warning":
                warning_count += 1
                accumulated_health_weight += (weight * 0.55)
            else:
                critical_count += 1
                accumulated_health_weight += (weight * 0.0)
                
            # Classify into standard subsystem
            sub_key = "Passive & Protection"
            sub_hint_upper = subsystem_hint.upper()
            role_upper = role.upper()
            
            if "POWER" in sub_hint_upper or "POWER" in role_upper or "REGULATOR" in role_upper or "LDO" in role_upper:
                sub_key = "Power Subsystem"
            elif "PROCESSING" in sub_hint_upper or "MCU" in role_upper or "CORE" in role_upper or "OSCILLATOR" in role_upper or "CLOCK" in role_upper:
                sub_key = "Processing Subsystem"
            elif "COMMUNICATION" in sub_hint_upper or "USB" in role_upper or "UART" in role_upper or "RF" in role_upper or "WIFI" in role_upper:
                sub_key = "Communication Subsystem"
            elif "I/O" in sub_hint_upper or "INPUT/OUTPUT" in sub_hint_upper or "CONNECTOR" in role_upper or "HEADER" in role_upper:
                sub_key = "Input/Output Subsystem"
                
            subsystems_map[sub_key]["components"].append(name)
            subsystems_map[sub_key]["total"] += 1
            if status == "Warning":
                subsystems_map[sub_key]["warning_penalties"] += 1
            elif status == "Critical":
                subsystems_map[sub_key]["critical_penalties"] += 1

        # Evaluate Subsystem Status
        subsystems = []
        for k, v in subsystems_map.items():
            if v["components"]:
                if v["critical_penalties"] > 0:
                    v["status"] = "Critical"
                elif v["warning_penalties"] > 0:
                    v["status"] = "Warning"
                else:
                    v["status"] = "Healthy"
                subsystems.append({
                    "name": k, 
                    "status": v["status"], 
                    "components": list(dict.fromkeys(v["components"]))[:8] # Deduplicate for display
                })

        # Calculate granular Electronic Life Index (0-100)
        weighted_ratio = (accumulated_health_weight / total_importance_weight) if total_importance_weight > 0 else 0
        life_index = int(round(weighted_ratio * 95))
        life_index = max(5, min(98, life_index))

        # Compute specific vitals scores
        def calc_sub_score(sub_entry):
            if sub_entry["total"] == 0:
                return 85
            if sub_entry["status"] == "Critical":
                return max(15, 40 - (sub_entry["critical_penalties"] * 10))
            if sub_entry["status"] == "Warning":
                return max(50, 75 - (sub_entry["warning_penalties"] * 8))
            return 96

        vitals = [
            {"name": "Power Stability", "score": calc_sub_score(subsystems_map["Power Subsystem"])},
            {"name": "Processing Core", "score": calc_sub_score(subsystems_map["Processing Subsystem"])},
            {"name": "Communication", "score": calc_sub_score(subsystems_map["Communication Subsystem"])},
            {"name": "Physical Integrity", "score": max(20, min(96, int((healthy_count / total_components) * 96)))}
        ]
        
        return {
            "lifeIndex": life_index,
            "vitals": vitals,
            "subsystems": subsystems
        }
