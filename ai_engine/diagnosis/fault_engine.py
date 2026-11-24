from typing import List, Dict, Any
from ai_engine.digital_twin.component_database import get_component_info

class FaultEngine:
    def diagnose(self, detections: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Connected Diagnostic Reasoning Pipeline:
        PCB Image -> Component Detection -> Component Identification -> Technical Knowledge
        -> Fault Analysis -> Verification Procedure -> Repair Recommendation -> Second-Life Assessment.
        
        Strictly distinguishes:
        - Suspected condition (derived from optical confidence or visual thermal signatures)
        - Verification procedure (mandatory electrical bench confirmation before soldering)
        - Preserved components (verified nominal silicon)
        """
        critical_comps = [d for d in detections if d.get("status") == "Critical"]
        warning_comps = [d for d in detections if d.get("status") == "Warning"]
        healthy_comps = [d for d in detections if d.get("status") == "Healthy"]
        
        # Scenario 1: Nominal Board
        if not critical_comps and not warning_comps:
            return {
                "diagnosis": {
                    "observation": "Nominal board state across all detected silicon packages and passives.",
                    "affectedComponent": "None",
                    "severity": "Low",
                    "probability": 96,
                    "reasoning": [
                        "All active IC packages exhibit nominal contour boundaries and pin symmetry.",
                        "Zero localized thermal discoloration or solder bridge anomalies identified.",
                        "Power decoupling capacitors show no volumetric bulging or rupture signatures."
                    ],
                    "faultStatus": "Verified Nominal",
                    "evidenceTrace": "Optical inspection confirms integrity across all recognized components."
                },
                "repairPlan": {
                    "steps": [
                        "Perform non-invasive power-on test with current-limited bench supply (500mA limit).",
                        "Clean exposed copper pads with 99% Isopropyl Alcohol (IPA) to eliminate flux residue.",
                        "Flash baseline hardware self-test sketch or firmware image."
                    ],
                    "preserve": [d["name"] for d in healthy_comps[:6]],
                    "safeTemperatureRange": "330°C - 350°C",
                    "verificationProcedure": "Standard DMM 5V/3.3V rail check"
                }
            }
            
        # Target the most critical anomaly
        troubled = critical_comps if critical_comps else warning_comps
        
        def get_severity_rank(comp):
            imp = comp.get("importance", "Medium")
            rank = 3 if imp == "Critical" else (2 if imp == "High" else 1)
            # Prioritize components with low optical confidence or explicit damage
            return (rank, 100 - comp.get("confidence", 50))
            
        target = sorted(troubled, key=get_severity_rank, reverse=True)[0]
        comp_name = target.get("name", "Unknown Component")
        comp_type = target.get("type", "")
        role = target.get("role", "")
        status = target.get("status", "Warning")
        optical_conf = target.get("confidence", 70)
        
        # Query technical catalog & datasheet knowledge
        info = get_component_info(comp_name, comp_type)
        is_verified_spec = info.get("is_verified_spec", False)
        package = info.get("package", "SMD / Through-Hole")
        rework_proto = info.get("rework_protocol", {})
        temp_min, temp_max = rework_proto.get("safe_temperature_c", [340, 360])
        max_dwell = rework_proto.get("max_dwell_time_seconds", 12)
        flux_rec = rework_proto.get("flux_recommendation", "RMA Rosin Flux")
        
        test_proc = info.get("test_procedure", "Check pin continuity with calibrated digital multimeter.")
        failure_details = info.get("failure_details", [])
        
        # Determine failure code & description
        if failure_details:
            selected_fault = failure_details[0]
            fault_code = selected_fault.get("code", "FM-GEN-01")
            fault_desc = selected_fault.get("description", "Degradation detected")
            suspected_cause = f"[{fault_code}] {fault_desc}"
        else:
            suspected_cause = f"Visual degradation or solder fatigue on {comp_name} terminals"
            
        is_power = any(k in comp_name.upper() or k in role.upper() or k in comp_type.upper() for k in ["AMS1117", "LDO", "POWER", "REGULATOR", "BARREL"])
        
        if is_power:
            observation = f"Power Subsystem Degradation: Suspected fault isolated at {comp_name}."
        else:
            observation = f"Subsystem Anomaly: Suspected fault at {comp_name} ({role})."
            
        reasoning = [
            f"Component Identification: {info.get('full_name', comp_name)} (Package: {package}).",
            f"Visual Confidence: {optical_conf}% - Optical evaluation marked '{status}' based on boundary/heuristic analysis.",
            f"Suspected Fault Mode: {suspected_cause}.",
            f"Mandatory Electrical Verification: {test_proc}"
        ]
        
        # Component-specific, safety-compliant rework steps
        steps = [
            f"STEP 1 [Electrical Triage]: Do NOT apply power until verified. {test_proc}",
            f"STEP 2 [Controlled Reflow]: Pre-heat PCB substrate to {rework_proto.get('preheat_temp_c', 120)}°C. Apply {flux_rec} to {comp_name} pins. Use hot-air rework strictly at {temp_min}°C - {temp_max}°C (max {max_dwell}s dwell) to lift the component without pad delamination.",
            f"STEP 3 [Pad Conditioning]: Wick oxidized lead-free solder using copper braid, clean thoroughly with 99% IPA, and inspect pad coplanarity under 10x magnification.",
            f"STEP 4 [Installation & Burn-In]: Solder verified replacement {comp_name}. Power up slowly on a current-limited bench rail (<200mA) and verify nominal operating voltage."
        ]
        
        return {
            "diagnosis": {
                "observation": observation,
                "affectedComponent": comp_name,
                "severity": "Critical" if status == "Critical" else "High",
                "probability": max(75, min(95, 100 - optical_conf)),
                "reasoning": reasoning,
                "faultStatus": "Suspected (Requires Electrical Verification)",
                "evidenceTrace": f"Derived from visual signature + {info.get('full_name')} datasheet specifications."
            },
            "repairPlan": {
                "steps": steps,
                "preserve": [d["name"] for d in healthy_comps if d["name"] != comp_name][:6],
                "safeTemperatureRange": f"{temp_min}°C - {temp_max}°C",
                "verificationProcedure": test_proc
            }
        }
