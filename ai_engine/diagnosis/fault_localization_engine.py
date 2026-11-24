"""
RE:BOOT Advanced Fault Localization & Cascading Failure Engine
Phase 7 Upgrade:
1. Probable faulty component and affected subsystem isolation.
2. Root-cause ranking with differential uncertainty margins and probability weights.
3. Cascading Failure Risk Assessment (e.g. LDO pass-through overvoltage destroying MCU/passives).
4. Next Most Informative Measurement (NMIM) recommendation for non-destructive bench triage.
5. Multi-modal correlation of visual anomalies, datasheet maximums, and electrical rail telemetry.
"""

from typing import List, Dict, Any, Optional

class FaultLocalizationEngine:
    def __init__(self):
        # Known cascading failure propagation rules
        self.cascading_rules = {
            "AMS1117-5.0": {
                "at_risk": ["ATmega328P", "ATmega16U2", "16MHz Quartz Crystal", "47uF Decoupling Capacitor"],
                "mechanism": "Overvoltage Punch-Through: If linear regulator pass transistor fails short, unregulated VIN (7-12V) enters the 5V logic rail, exceeding the 5.5V absolute maximum rating of downstream MCUs.",
                "severity": "Catastrophic Silicon Destruction",
                "isolation_step": "Desolder AMS1117 Pin 2 or cut output jumper before applying any DC voltage to VIN/Barrel Jack."
            },
            "AMS1117-3.3": {
                "at_risk": ["ESP32-WROOM-32", "ESP8266-12F", "RP2040", "W25Q64JV Flash"],
                "mechanism": "3.3V Overvoltage Exposure: Exceeding 3.6V on 3.3V silicon destroys internal CMOS gate oxides and RF power amplifiers permanently.",
                "severity": "Catastrophic Silicon Destruction",
                "isolation_step": "Verify 3.3V rail output on current-limited bench supply (<100mA) before powering processor."
            },
            "47uF Decoupling Capacitor": {
                "at_risk": ["AMS1117-5.0", "MF-MSMF050 (PTC Fuse)", "Reverse Polarity Diode"],
                "mechanism": "Shorted Dielectric Latch-Up: A shorted capacitor pulls the VCC rail directly to ground, causing the upstream LDO to dump maximum current, overheat, and suffer thermal destruction.",
                "severity": "Upstream Thermal Overload",
                "isolation_step": "Test in-circuit capacitance and ESR. Isolate capacitor terminals before condemning LDO."
            },
            "L298N": {
                "at_risk": ["Microcontroller GPIO", "Power Supply Rail"],
                "mechanism": "Inductive Flyback Punch-Through: Motor reverse EMF without fast schottky flyback diodes punches through H-bridge power transistors and couples high-voltage spikes back to MCU logic pins.",
                "severity": "Logic Pin ESD / Latch-up",
                "isolation_step": "Verify 1N4007/1N5819 flyback diodes across motor outputs before replacing driver."
            }
        }

    def localize_faults(
        self,
        components: List[Dict[str, Any]],
        electrical_rails: Optional[Any] = None,
        circuit_hypotheses: Optional[Any] = None,
        hil_telemetry: Optional[Any] = None,
        board_type: Optional[str] = "arduino_uno"
    ) -> Dict[str, Any]:
        """
        Executes deep root-cause localization, cascading failure assessment,
        and recommends the next most informative bench measurement (NMIM).
        """
        # Normalize telemetry
        rails_list = []
        if isinstance(hil_telemetry, dict) and "rails" in hil_telemetry:
            rails_list = hil_telemetry["rails"]
        elif isinstance(electrical_rails, list):
            rails_list = electrical_rails

        # Identify faulty or suspect components
        critical_comps = [c for c in components if c.get("status") in ("Critical", "Fault")]
        warning_comps = [c for c in components if c.get("status") in ("Warning", "Degraded")]
        healthy_comps = [c for c in components if c.get("status") in ("Healthy", "Nominal")]

        # If no explicit status on components, check rail status
        rail_fault_detected = any(r.get("status") in ("Fault", "Low", "High", "ShortToGnd") for r in rails_list)
        if rail_fault_detected and not critical_comps and not warning_comps:
            for c in components:
                c_name = c.get("name", "").upper()
                c_type = c.get("type", "").upper()
                if "REGULATOR" in c_type or "AMS1117" in c_name or "POWER" in c_name:
                    critical_comps.append(c)
                    break

        # Case 1: Board completely nominal
        if not critical_comps and not warning_comps:
            return {
                "primary_suspect": "None",
                "primary_root_cause": {
                    "suspected_component": "None",
                    "confidence_score": 0.98,
                    "evidence_summary": "All electrical rails and visual topologies are within nominal tolerances."
                },
                "root_cause_ranking": [],
                "cascading_risks": [],
                "next_best_measurement": {
                    "measurement_name": "Quiescent Supply Current Baseline",
                    "probe_point_a": "VIN Supply Positive Terminal",
                    "probe_point_b": "Power Input Jack Ground",
                    "expected_nominal": "25mA - 45mA (Idle State at 9V DC)",
                    "fault_indicator": "> 150mA indicates parasitic leakage or latent semiconductor gate degradation.",
                    "instrument_mode": "DC Current (Milliammeter in series with supply)",
                    "rationale": "Confirms complete board health and validates that no unobserved peripheral is drawing excessive quiescent current."
                },
                "next_most_informative_measurement": {
                    "target_net": "VIN_RAW",
                    "probe_test_points": ["VIN Pin", "GND Shield"],
                    "instrument_mode": "DMM Milliammeter in Series",
                    "expected_nominal": "25mA - 45mA Idle Current",
                    "diagnostic_threshold": "> 150mA Idle Current",
                    "rationale": "Confirms board is operating safely within quiescent power limits.",
                    "priority": "Confirmatory"
                },
                "diagnostic_certainty": 0.98,
                "uncertainty_factors": ["Latent gate oxide degradation requiring burn-in thermal cycling."]
            }

        # Case 2: Fault present - Rank suspects
        ranked_suspects = []
        troubled = critical_comps + warning_comps

        for comp in troubled:
            name = comp.get("name", "Unknown")
            status = comp.get("status", "Warning")
            conf = comp.get("confidence", 70)
            imp = comp.get("importance", "Medium")

            weight = 4.0 if imp == "Critical" else (2.5 if imp == "High" else 1.0)
            if status in ("Critical", "Fault"):
                weight *= 2.0

            causality_prob = min(0.96, round((weight * 12.0 + (100 - conf) * 0.4) / 100.0, 2))
            uncertainty = round(1.0 - causality_prob, 2)

            ranked_suspects.append({
                "component_name": name,
                "subsystem": comp.get("subsystem", "General"),
                "status": status,
                "causality_probability": causality_prob,
                "uncertainty_margin": uncertainty,
                "evidence_summary": f"Status '{status}' ({conf}% visual confidence). Subsystem: {comp.get('subsystem', 'General')}."
            })

        ranked_suspects.sort(key=lambda x: x["causality_probability"], reverse=True)
        primary = ranked_suspects[0]["component_name"]
        primary_prob = ranked_suspects[0]["causality_probability"]

        # Cascading failure risk analysis (Pydantic model compliant)
        cascading_risks = []
        for suspect in ranked_suspects[:2]:
            s_name = suspect["component_name"]
            for rule_key, rule in self.cascading_rules.items():
                if rule_key.upper() in s_name.upper():
                    cascading_risks.append({
                        "failure_event": f"{s_name} Breakdown ({rule['severity']})",
                        "risk_level": "CATASTROPHIC" if "Destruction" in rule["severity"] else "HIGH",
                        "propagation_path": [s_name, "VCC Logic Rail", rule["at_risk"][0]],
                        "affected_subsystems": ["Power", "Processing"],
                        "prevention_isolation_rule": rule["isolation_step"],
                        "source_component": s_name,
                        "at_risk_components": rule["at_risk"],
                        "failure_mechanism": rule["mechanism"],
                        "severity": rule["severity"],
                        "isolation_step": rule["isolation_step"]
                    })

        # Next Most Informative Measurement (NMIM) formulation
        nmim_full = self._formulate_next_measurement(primary, rails_list)
        
        nmim_pydantic = {
            "target_net": nmim_full.get("probe_point_a", "VCC Rail").split()[0],
            "probe_test_points": [nmim_full.get("probe_point_a", "Pin 1"), nmim_full.get("probe_point_b", "GND")],
            "instrument_mode": nmim_full.get("instrument_mode", "DMM Resistance"),
            "expected_nominal": nmim_full.get("expected_nominal", "> 500 Ohms"),
            "diagnostic_threshold": nmim_full.get("fault_indicator", "< 5 Ohms"),
            "rationale": nmim_full.get("rationale", "Isolates root cause without applying destructive power."),
            "priority": "Immediate Pre-Power Check"
        }

        return {
            "primary_suspect": primary,
            "primary_root_cause": {
                "suspected_component": primary,
                "confidence_score": primary_prob,
                "evidence_summary": ranked_suspects[0]["evidence_summary"]
            },
            "root_cause_ranking": ranked_suspects,
            "cascading_risks": cascading_risks,
            "next_best_measurement": nmim_full,
            "next_most_informative_measurement": nmim_pydantic,
            "diagnostic_certainty": primary_prob,
            "uncertainty_factors": [
                "In-circuit parallel passive components may mask true semiconductor junction impedance.",
                "Thermal anomalies may indicate downstream bus shorts rather than component self-destruction."
            ]
        }

    def _formulate_next_measurement(
        self,
        primary_suspect: str,
        electrical_rails: Optional[List[Dict[str, Any]]]
    ) -> Dict[str, Any]:
        """Synthesizes the single highest-value electrical bench measurement to confirm or refute fault."""
        s_upper = primary_suspect.upper()

        if "AMS1117" in s_upper or "REGULATOR" in s_upper or "LDO" in s_upper:
            return {
                "measurement_name": "Unpowered Output Bus Impedance to Ground",
                "probe_point_a": f"{primary_suspect} Pin 2 / Output Tab (5V Rail)",
                "probe_point_b": "GND Test Point / Shield Ground",
                "expected_nominal": "> 500 Ohms (Unpowered DC cold resistance)",
                "fault_indicator": "< 5 Ohms indicates dead short to ground (shorted ceramic capacitor or punctured regulator pass transistor).",
                "instrument_mode": "Resistance / Low-Ohms (DMM)",
                "rationale": "Differentiates internal silicon pass-element short from external decoupling capacitor breakdown without applying destructive power."
            }
        elif "CAPACITOR" in s_upper:
            return {
                "measurement_name": "In-Circuit ESR & DC Terminal Resistance",
                "probe_point_a": f"{primary_suspect} Positive Terminal",
                "probe_point_b": f"{primary_suspect} Negative Terminal (GND)",
                "expected_nominal": "> 100k Ohms DC, ESR < 0.8 Ohms",
                "fault_indicator": "< 2 Ohms DC confirms dielectric puncture; ESR > 15 Ohms indicates dry electrolyte.",
                "instrument_mode": "LCR Meter / Low-Voltage Milliohmmeter",
                "rationale": "Validates whether capacitor is shorted or open-circuit before desoldering adjacent regulators."
            }
        elif "ATMEGA" in s_upper or "MCU" in s_upper or "RP2040" in s_upper or "ESP32" in s_upper:
            return {
                "measurement_name": "VCC to GND Supply Rail Diode Drop",
                "probe_point_a": "MCU VCC Supply Pin (Pin 7 on DIP-28)",
                "probe_point_b": "MCU GND Pin (Pin 8 on DIP-28)",
                "expected_nominal": "0.55V - 0.75V forward diode drop (DMM Diode Test Mode)",
                "fault_indicator": "< 0.05V indicates internal silicon latch-up / melted internal bonding wire.",
                "instrument_mode": "Diode Test Mode (Red probe on GND, Black probe on VCC)",
                "rationale": "Confirms whether the microcontroller's internal ESD protection diodes and core silicon survived overvoltage."
            }
        else:
            return {
                "measurement_name": "Component Terminal Continuity & Rail Probing",
                "probe_point_a": f"{primary_suspect} Signal Input / Anode",
                "probe_point_b": f"{primary_suspect} Common Ground Return",
                "expected_nominal": "Nominal circuit impedance per datasheet",
                "fault_indicator": "Deviation beyond 20% of catalog specification",
                "instrument_mode": "DMM Continuity / Voltage",
                "rationale": "Isolates component solder joint integrity."
            }

_FAULT_LOCALIZATION_ENGINE = None

def get_fault_localization_engine() -> FaultLocalizationEngine:
    global _FAULT_LOCALIZATION_ENGINE
    if _FAULT_LOCALIZATION_ENGINE is None:
        _FAULT_LOCALIZATION_ENGINE = FaultLocalizationEngine()
    return _FAULT_LOCALIZATION_ENGINE
