from typing import List, Dict, Any

class SecondLifeRecommender:
    def recommend(self, life_index: int, detections: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Dynamically recommends second life applications based on the board's health.
        """
        has_mcu = any("MCU" in d["type"].upper() for d in detections if d["status"] == "Healthy")
        has_comm = any("USB" in d["type"].upper() or "COMM" in d.get("role", "").upper() for d in detections if d["status"] == "Healthy")
        
        recovered = []
        if has_mcu: recovered.append("Processing")
        if has_comm: recovered.append("Communication")
        recovered.append("GPIO Expansion")
        
        if life_index > 85:
            rec = "SMART AGRICULTURE NODE"
            alt = "Industrial IoT Endpoint"
            comp = min(98, life_index + 5)
        elif life_index > 50 and has_mcu:
            rec = "EDUCATIONAL ELECTRONICS KIT"
            alt = "Basic Environmental Monitor"
            comp = min(85, life_index + 10)
        else:
            rec = "COMPONENT HARVESTING"
            alt = "E-Waste Recycling"
            comp = max(10, life_index)
            recovered = ["Passive Components", "Connectors"]
            
        return {
            "recommendation": rec,
            "compatibility": comp,
            "alternative": alt,
            "recoveredCapabilities": recovered
        }