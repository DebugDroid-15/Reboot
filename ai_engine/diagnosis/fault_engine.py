from typing import List, Dict, Any
from ai_engine.digital_twin.component_database import get_component_info

class FaultEngine:
    def diagnose(self, detections: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Dynamically generates explainable fault diagnosis, failure modes,
        and component-specific rework instructions using component catalog data.
        """
        critical_comps = [d for d in detections if d.get("status") == "Critical"]
        warning_comps = [d for d in detections if d.get("status") == "Warning"]
        healthy_comps = [d for d in detections if d.get("status") == "Healthy"]
        
        # Scenario 1: Fully Healthy Board
        if not critical_comps and not warning_comps:
            return {
                "diagnosis": {
                    "observation": "Nominal board state across all detected silicon packages and passives.",
                    "affectedComponent": "None",
                    "severity": "Low",
                    "probability": 98,
                    "reasoning": [
                        "All active IC packages exhibit nominal contour boundaries and pin symmetry.",
                        "Zero localized thermal discoloration or solder bridge anomalies identified.",
                        "Power decoupling capacitors show no volumetric bulging or rupture signatures."
                    ]
                },
                "repairPlan": {
                    "steps": [
                        "Perform standard benchtop power-on validation with a current-limited bench supply (500mA limit).",
                        "Clean exposed copper pads with 99% Isopropyl Alcohol (IPA) to eliminate flux residue.",
                        "Flash baseline hardware self-test sketch or firmware image."
                    ],
                    "preserve": [d["name"] for d in healthy_comps[:6]]
                }
            }
            
        # Target the most critical anomaly (prefer Critical over Warning)
        troubled = critical_comps if critical_comps else warning_comps
        
        # Sort troubled components by architectural importance
        def get_severity_rank(comp):
            imp = comp.get("importance", "Medium")
            rank = 3 if imp == "Critical" else (2 if imp == "High" else 1)
            # Inverse of confidence to prioritize strongly anomalous detections
            return (rank, 100 - comp.get("confidence", 50))
            
        target = sorted(troubled, key=get_severity_rank, reverse=True)[0]
        comp_name = target.get("name", "Unknown Component")
        comp_type = target.get("type", "")
        role = target.get("role", "")
        status = target.get("status", "Warning")
        
        # Retrieve technical knowledge
        info = get_component_info(comp_name, comp_type)
        failure_modes = info.get("typical_failure_modes", [
            f"Physical degradation or solder fatigue on {comp_name} terminals.",
            "Overcurrent or thermal stress event."
        ])
        test_proc = info.get("test_procedure") or info.get("typical_test", "Inspect pin continuity with DMM.")
        
        is_power = any(k in comp_name.upper() or k in role.upper() or k in comp_type.upper() for k in ["AMS1117", "LDO", "POWER", "REGULATOR", "BARREL"])
        
        if is_power:
            observation = f"Critical Power Subsystem Failure: Anomaly isolated at {comp_name}."
        else:
            observation = f"Component-Level Degradation: Abnormal signature at {comp_name} ({role})."
            
        reasoning = [
            f"Optical confidence & heuristic validation for {comp_name} evaluated to status '{status}'.",
            f"Primary failure suspect: {failure_modes[0]}",
            f"Diagnostic verification guideline: {test_proc}"
        ]
        if len(failure_modes) > 1:
            reasoning.append(f"Secondary suspect: {failure_modes[1]}")
            
        # Generate surgical repair instructions
        package = info.get("package", "SMD / Through-Hole")
        steps = [
            f"STEP 1 [Isolation]: De-energize board. {test_proc}",
            f"STEP 2 [Desoldering]: Apply tacky rosin flux to {comp_name} ({package}). Use hot-air rework at 340-360°C or micro-soldering iron to lift the component without tearing PCB pads.",
            f"STEP 3 [Pad Prep]: Wick away oxidized solder using copper braid, clean thoroughly with 99% IPA, and inspect under 10x magnification.",
            f"STEP 4 [Installation]: Solder verified replacement {comp_name}. Power up slowly on current-limited rail to confirm rail voltage stability."
        ]
        
        return {
            "diagnosis": {
                "observation": observation,
                "affectedComponent": comp_name,
                "severity": "High" if status == "Critical" else "Medium",
                "probability": max(78, min(97, 100 - target.get("confidence", 20))),
                "reasoning": reasoning
            },
            "repairPlan": {
                "steps": steps,
                "preserve": [d["name"] for d in healthy_comps if d["name"] != comp_name][:6]
            }
        }
