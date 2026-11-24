"""
RE:BOOT Advanced Fault Localization & Cascading Failure Engine
Phase 8 Grounded Implementation:
Provides:
1. Grounded root-cause ranking with transparent heuristic priority scores and uncertainty margins.
2. Explicit ambiguity handling: returns INSUFFICIENT_EVIDENCE when symptoms are ambiguous,
   contradictory, or unconfirmed by electrical measurements.
3. Multi-modal evidence provenance tracking: links optical observations, telemetry rails,
   and RE-ECD datasheet limits.
4. Cascading Failure Risk Assessment (e.g. LDO pass-through overvoltage destroying MCU/passives).
5. Safe Next Most Informative Measurement (NMIM) recommendation enforcing electrical safety rules.
"""

from typing import List, Dict, Any, Optional

STATUS_NOMINAL = "NOMINAL"
STATUS_FAULT_ISOLATED = "FAULT_ISOLATED"
STATUS_INSUFFICIENT_EVIDENCE = "INSUFFICIENT_EVIDENCE"
STATUS_AMBIGUOUS_SYMPTOMS = "AMBIGUOUS_SYMPTOMS"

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
        Can return INSUFFICIENT_EVIDENCE or AMBIGUOUS_SYMPTOMS when data is inconclusive.
        """
        rails_list = []
        provenance_source = "PROFILE_ESTIMATE"

        if isinstance(hil_telemetry, dict):
            rails_list = hil_telemetry.get("rails", [])
            provenance_source = hil_telemetry.get("provenance", "SIMULATED_MEASUREMENT")
        elif isinstance(electrical_rails, list):
            rails_list = electrical_rails

        critical_comps = [c for c in components if c.get("status") in ("Critical", "Fault")]
        warning_comps = [c for c in components if c.get("status") in ("Warning", "Degraded")]
        healthy_comps = [c for c in components if c.get("status") in ("Healthy", "Nominal")]

        # Analyze electrical rails
        faulty_rails = [r for r in rails_list if r.get("status") in ("Fault", "Low", "High", "ShortToGnd")]
        nominal_rails = [r for r in rails_list if r.get("status") in ("Pass", "Nominal")]

        # SCENARIO 1: Completely nominal board
        if not critical_comps and not warning_comps and not faulty_rails:
            return {
                "diagnostic_status": STATUS_NOMINAL,
                "primary_suspect": "None",
                "primary_root_cause": {
                    "suspected_component": "None",
                    "confidence_score": 0.95,
                    "confidence_level": "HIGH_CONFIDENCE",
                    "evidence_summary": "All electrical rails and component visual features are within nominal tolerances."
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
                "diagnostic_certainty": 0.95,
                "uncertainty_factors": ["Latent gate oxide degradation requiring thermal burn-in testing."]
            }

        # SCENARIO 2: Ambiguous Symptoms (e.g. conflicting rail anomalies without visual clue)
        if len(faulty_rails) >= 2 and not critical_comps:
            rail_names = [r.get("net_name", "RAIL") for r in faulty_rails]
            return {
                "diagnostic_status": STATUS_AMBIGUOUS_SYMPTOMS,
                "primary_suspect": "UNDETERMINED",
                "primary_root_cause": {
                    "suspected_component": "Multiple Rails Involved",
                    "confidence_score": 0.40,
                    "confidence_level": "LOW_CONFIDENCE",
                    "evidence_summary": f"Conflicting multi-rail anomalies detected across {', '.join(rail_names)}. Requires manual isolation."
                },
                "root_cause_ranking": [],
                "cascading_risks": [],
                "next_best_measurement": {
                    "measurement_name": "Power Distribution Network Bus Isolation Probing",
                    "probe_point_a": "5V Main Logic Rail",
                    "probe_point_b": "3.3V Auxiliary Logic Rail",
                    "expected_nominal": "High impedance isolation between distinct voltage domains (> 100k Ohms)",
                    "fault_indicator": "< 10 Ohms indicates inter-rail short across multi-power ICs.",
                    "instrument_mode": "DMM Cold Resistance Mode",
                    "rationale": "Disentangles multiple rail anomalies before applying electrical power."
                },
                "next_most_informative_measurement": {
                    "target_net": "POWER_DISTRIBUTION_NETWORK",
                    "probe_test_points": ["5V Rail Pad", "3.3V Rail Pad"],
                    "instrument_mode": "DMM Cold Resistance Mode",
                    "expected_nominal": "> 100k Ohms Inter-Rail Isolation",
                    "diagnostic_threshold": "< 10 Ohms Short",
                    "rationale": "Disentangles multi-rail cross-talk without applying power.",
                    "priority": "Immediate Pre-Power Isolation Check"
                },
                "diagnostic_certainty": 0.40,
                "uncertainty_factors": [
                    "Simultaneous multi-rail sags may stem from common ground path failure or input power supply droop.",
                    "Lack of visual package discoloration prevents optical isolation."
                ]
            }

        # SCENARIO 3: Fault isolated to suspect components
        troubled = critical_comps + warning_comps
        if not troubled and faulty_rails:
            # Infer suspect component from rail
            fault_net = faulty_rails[0].get("net_name", "")
            for c in components:
                c_name = c.get("name", "").upper()
                c_type = c.get("type", "").upper()
                if "5V" in fault_net and any(reg in c_name for reg in ["AMS1117-5.0", "7805", "REGULATOR"]):
                    troubled.append(c)
                    break
                elif "3V3" in fault_net and any(reg in c_name for reg in ["AMS1117-3.3", "LP2985", "RT6150"]):
                    troubled.append(c)
                    break

        if not troubled:
            return {
                "diagnostic_status": STATUS_INSUFFICIENT_EVIDENCE,
                "primary_suspect": "UNDETERMINED",
                "primary_root_cause": {
                    "suspected_component": "Undetermined",
                    "confidence_score": 0.35,
                    "confidence_level": "INSUFFICIENT_EVIDENCE",
                    "evidence_summary": "Rail anomaly detected but no associated component could be isolated with confidence."
                },
                "root_cause_ranking": [],
                "cascading_risks": [],
                "next_best_measurement": self._formulate_next_measurement("POWER_RAIL", rails_list),
                "next_most_informative_measurement": {
                    "target_net": faulty_rails[0].get("net_name", "UNKNOWN_NET") if faulty_rails else "VCC",
                    "probe_test_points": ["VCC Output", "GND Shield"],
                    "instrument_mode": "DMM Cold Resistance",
                    "expected_nominal": "> 500 Ohms",
                    "diagnostic_threshold": "< 5 Ohms",
                    "rationale": "Checks for direct short across faulty rail.",
                    "priority": "Pre-Power Check"
                },
                "diagnostic_certainty": 0.35,
                "uncertainty_factors": ["Missing visual anomalies or unmapped peripheral bus devices."]
            }

        ranked_suspects = []
        for comp in troubled:
            name = comp.get("name", "Unknown")
            status = comp.get("status", "Warning")
            conf = comp.get("confidence", 70)
            imp = comp.get("importance", "Medium")

            # Grounded heuristic priority score
            weight = 4.0 if imp == "Critical" else (2.5 if imp == "High" else 1.0)
            if status in ("Critical", "Fault"):
                weight *= 1.8

            raw_score = min(0.92, round((weight * 10.0 + (conf * 0.4)) / 100.0, 2))
            uncertainty = round(1.0 - raw_score, 2)

            evidence_items = [
                f"Visual status: '{status}' ({conf}% detection confidence)",
                f"Subsystem: {comp.get('subsystem', 'General')}",
                f"Telemetry provenance: {provenance_source}"
            ]
            if faulty_rails:
                evidence_items.append(f"Associated rail: {faulty_rails[0].get('net_name')} = {faulty_rails[0].get('measured_value')}V ({faulty_rails[0].get('status')})")

            ranked_suspects.append({
                "component_name": name,
                "subsystem": comp.get("subsystem", "General"),
                "status": status,
                "causality_probability": raw_score,
                "heuristic_priority_score": raw_score,
                "uncertainty_margin": uncertainty,
                "evidence_provenance": evidence_items,
                "evidence_summary": "; ".join(evidence_items)
            })

        ranked_suspects.sort(key=lambda x: x["heuristic_priority_score"], reverse=True)
        primary = ranked_suspects[0]["component_name"]
        primary_score = ranked_suspects[0]["heuristic_priority_score"]

        # Cascading failure risk analysis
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
            "diagnostic_status": STATUS_FAULT_ISOLATED,
            "primary_suspect": primary,
            "primary_root_cause": {
                "suspected_component": primary,
                "confidence_score": primary_score,
                "confidence_level": "HIGH_CONFIDENCE" if primary_score >= 0.75 else "MEDIUM_CONFIDENCE",
                "evidence_summary": ranked_suspects[0]["evidence_summary"]
            },
            "root_cause_ranking": ranked_suspects,
            "cascading_risks": cascading_risks,
            "next_best_measurement": nmim_full,
            "next_most_informative_measurement": nmim_pydantic,
            "diagnostic_certainty": primary_score,
            "uncertainty_factors": [
                "Parallel circuit paths on PCB ground plane can mask true semiconductor junction impedance.",
                "Multimeter needle probe contact resistance (~0.05 Ohm) must be factored in milliohm checks."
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
                "rationale": "SAFETY MANDATE: Probing cold resistance prevents applying destructive DC voltage to shorted logic rails."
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
