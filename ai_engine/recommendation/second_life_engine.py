from typing import List, Dict, Any

class SecondLifeRecommender:
    def recommend(self, life_index: int, detections: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Dynamically calculates actionable second-life applications, hardware compatibility,
        and quantified environmental/e-waste diversion metrics.
        """
        healthy_comps = [d for d in detections if d.get("status") == "Healthy"]
        
        has_mcu = any(
            any(k in d.get("type", "").upper() or k in d.get("name", "").upper() 
                for k in ["MCU", "ATMEGA", "ESP32", "STM32", "IC"])
            for d in healthy_comps
        )
        has_comm = any(
            any(k in d.get("type", "").upper() or k in d.get("name", "").upper() or k in d.get("role", "").upper()
                for k in ["USB", "UART", "WIFI", "COMMUNICATION", "BLE"])
            for d in healthy_comps
        )
        has_ldo = any(
            any(k in d.get("type", "").upper() or k in d.get("name", "").upper() or k in d.get("role", "").upper()
                for k in ["LDO", "REGULATOR", "POWER"])
            for d in healthy_comps
        )
        has_headers = any(
            any(k in d.get("type", "").upper() or k in d.get("name", "").upper() or k in d.get("role", "").upper()
                for k in ["CONNECTOR", "HEADER", "GPIO"])
            for d in healthy_comps
        )
        
        recovered = []
        if has_mcu: 
            recovered.append("Core Microcontroller Processing")
        if has_comm: 
            recovered.append("USB-Serial / RF Communication Bus")
        if has_ldo: 
            recovered.append("Regulated Power Delivery Network")
        if has_headers: 
            recovered.append("Hardware GPIO & Peripheral Expansion")
            
        if not recovered:
            recovered = ["Passive Surface Mount Passives", "Terminal Connectors"]

        # Formulate second life recommendation strategy
        if life_index >= 80:
            rec = "SMART AGRICULTURE & EDGE SENSING NODE"
            alt = "Industrial Modbus/Telemetry Gateway"
            comp = min(98, life_index + 6)
        elif life_index >= 55 and has_mcu:
            rec = "EDUCATIONAL STEM EMBEDDED SYSTEM KIT"
            alt = "Offline Environmental Data Logger (SD Storage)"
            comp = min(88, life_index + 12)
        elif has_mcu:
            rec = "CUSTOM DEV BOARD HARVESTING (CORE IC EXTRACTION)"
            alt = "Minimalist Breadboard Prototyping Module"
            comp = 76
            recovered.insert(0, "Extracted Active Silicon IC")
        else:
            rec = "COMPONENT HARVESTING & COPPER RECOVERY"
            alt = "Passive Component Benchtop Assortment"
            comp = max(25, life_index + 15)

        return {
            "recommendation": rec,
            "compatibility": comp,
            "alternative": alt,
            "recoveredCapabilities": recovered
        }
