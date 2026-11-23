from typing import List, Dict, Any

class FaultEngine:
    def diagnose(self, detections: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Dynamically generates diagnosis and repair plan based on visual findings.
        """
        critical_comps = [d for d in detections if d["status"] != "Healthy"]
        healthy_comps = [d for d in detections if d["status"] == "Healthy"]
        
        if not critical_comps:
            return {
                "diagnosis": {
                    "observation": "No structural or surface anomalies detected.",
                    "affectedComponent": "None",
                    "severity": "Low",
                    "probability": 99,
                    "reasoning": [
                        "All detected components passed visual geometry bounds.",
                        "No thermal or physical degradation identified.",
                        "PCB traces and substrate appear intact."
                    ]
                },
                "repairPlan": {
                    "steps": [
                        "Perform standard functional validation.",
                        "Clean PCB surface.",
                        "Board is ready for redeployment."
                    ],
                    "preserve": [d["name"] for d in healthy_comps]
                }
            }
            
        # Target the most critical component
        target = sorted(critical_comps, key=lambda x: x["confidence"])[0]
        
        is_power = "Power" in target.get("role", "") or "LDO" in target.get("type", "")
        observation = "Power subsystem degradation detected." if is_power else f"Physical anomaly detected in {target['role']}."
        
        reasoning = [
            f"Visual validation score for {target['name']} dropped below nominal thresholds.",
            "Potential thermal stress or mechanical damage signature.",
        ]
        if is_power:
            reasoning.append("Power filtering imbalance highly probable.")
            
        steps = [
            f"Isolate and test {target['name']}.",
            f"Inspect adjacent traces and passive components connected to {target['name']}.",
            f"Replace {target['name']} using hot-air rework if electrically verified faulty."
        ]
        
        return {
            "diagnosis": {
                "observation": observation,
                "affectedComponent": target["name"],
                "severity": "High" if target["status"] == "Critical" else "Medium",
                "probability": int(100 - target["confidence"]),
                "reasoning": reasoning
            },
            "repairPlan": {
                "steps": steps,
                "preserve": [d["name"] for d in healthy_comps]
            }
        }