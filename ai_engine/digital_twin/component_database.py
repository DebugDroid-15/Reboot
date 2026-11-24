"""
RE:BOOT Component Database & Dataset Loader
Integrates normalized JSON dataset into the active AI engine.
Provides deep datasheet specifications, failure modes, electrical test procedures,
and safe rework parameters with full traceability.
"""
import os
import json
from typing import Dict, Any, Optional, List

DATASET_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/reboot_component_dataset.json"))

class ComponentDataset:
    def __init__(self, dataset_path: str = DATASET_PATH):
        self.dataset_path = dataset_path
        self.records: Dict[str, Dict[str, Any]] = {}
        self.part_number_index: Dict[str, str] = {}
        self.category_index: Dict[str, List[str]] = {}
        self.load_dataset()

    def load_dataset(self):
        if not os.path.exists(self.dataset_path):
            print(f"[ComponentDataset] Warning: {self.dataset_path} not found. Running with minimal fallback.")
            return

        with open(self.dataset_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        for comp in data.get("components", []):
            cid = comp["component_id"]
            self.records[cid] = comp
            # Index by normalized part number
            norm_pn = self._normalize(comp["part_number"])
            self.part_number_index[norm_pn] = cid
            
            cat = comp.get("category", "General").upper()
            if cat not in self.category_index:
                self.category_index[cat] = []
            self.category_index[cat].append(cid)
            
        print(f"[ComponentDataset] Loaded {len(self.records)} verified components from dataset.")

    def _normalize(self, text: str) -> str:
        return text.replace(" ", "").replace("-", "").replace("_", "").upper()

    def get_by_part_number(self, part_number: str) -> Optional[Dict[str, Any]]:
        norm = self._normalize(part_number)
        if norm in self.part_number_index:
            return self.records[self.part_number_index[norm]]
        
        # Fuzzy match
        for key, cid in self.part_number_index.items():
            if key in norm or norm in key:
                return self.records[cid]
        return None

    def query(self, name: str, comp_type: str = "") -> Dict[str, Any]:
        """
        Main query entry point: returns rich datasheet record or structured generic fallback.
        """
        match = self.get_by_part_number(name)
        if match:
            return {
                "name": match["part_number"],
                "full_name": f"{match['manufacturer_ref']} {match['part_number']}",
                "category": match["category"],
                "subsystem": match["subsystem"],
                "importance": "Critical" if match["electrical_specs"]["criticality_weight"] >= 3.5 else ("High" if match["electrical_specs"]["criticality_weight"] >= 2.5 else "Medium"),
                "package": match["package"]["standard_name"],
                "voltage_nominal": f"{match['electrical_specs']['voltage_nominal_v']}V",
                "voltage_range": match["electrical_specs"]["voltage_range_v"],
                "typical_failure_modes": [f"{fm['code']}: {fm['description']}" for fm in match["failure_modes"]],
                "failure_details": match["failure_modes"],
                "test_procedure": match["failure_modes"][0]["electrical_verification"] if match["failure_modes"] else "Measure VCC continuity to GND.",
                "rework_protocol": match["rework_protocol"],
                "salvage_value_usd": match.get("salvage_value_usd", 0.50),
                "is_verified_spec": True
            }
            
        # Generic classification fallback
        type_upper = (comp_type or name).upper()
        if any(k in type_upper for k in ["MCU", "IC", "PROCESSOR"]):
            subsystem = "Processing"
            importance = "Critical"
            test = "Check supply rail voltage (5V/3.3V) across decoupling capacitor and probe reset line."
            temp_range = [330, 350]
        elif any(k in type_upper for k in ["LDO", "REGULATOR", "POWER"]):
            subsystem = "Power"
            importance = "Critical"
            test = "Verify input voltage, check regulated output voltage against ground with 100mA load."
            temp_range = [340, 360]
        elif any(k in type_upper for k in ["USB", "UART", "COMM"]):
            subsystem = "Communication"
            importance = "High"
            test = "Measure D+/D- line diode drop to GND (~0.65V). Verify host OS enumeration."
            temp_range = [330, 350]
        elif any(k in type_upper for k in ["CAPACITOR", "CAP"]):
            subsystem = "Power"
            importance = "Medium"
            test = "Perform in-circuit ESR check. Resistance across terminals must exceed 100k ohms DC."
            temp_range = [330, 350]
        elif any(k in type_upper for k in ["RESISTOR"]):
            subsystem = "Input/Output"
            importance = "Low"
            test = "Measure resistance with digital multimeter; verify within nominal tolerance."
            temp_range = [320, 340]
        elif any(k in type_upper for k in ["CONNECTOR", "HEADER", "PIN"]):
            subsystem = "Input/Output"
            importance = "Medium"
            test = "Inspect for bent or oxidized pins. Check terminal continuity (<0.1 ohm)."
            temp_range = [330, 350]
        else:
            subsystem = "Input/Output"
            importance = "Medium"
            test = "Inspect solder joint fillets and verify absence of adjacent trace bridging."
            temp_range = [330, 350]

        return {
            "name": name,
            "full_name": f"Generic {comp_type or name}",
            "category": comp_type or "Component",
            "subsystem": subsystem,
            "importance": importance,
            "package": "SMD / THT",
            "voltage_nominal": "Standard Logic Level",
            "voltage_range": [3.3, 5.0],
            "typical_failure_modes": ["Solder fatigue or thermal stress", "Overvoltage latch-up"],
            "failure_details": [],
            "test_procedure": test,
            "rework_protocol": {
                "safe_temperature_c": temp_range,
                "preheat_temp_c": 110,
                "max_dwell_time_seconds": 10,
                "flux_recommendation": "RMA No-Clean Rosin Flux",
                "notes": "Follow standard IPC/JEDEC J-STD-020 reflow guidance."
            },
            "salvage_value_usd": 0.25,
            "is_verified_spec": False
        }

# Global Singleton Instance
_GLOBAL_DATASET = ComponentDataset()

def get_component_info(name: str, comp_type: str = "") -> Dict[str, Any]:
    return _GLOBAL_DATASET.query(name, comp_type)
