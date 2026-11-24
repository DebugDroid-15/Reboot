"""
RE:BOOT Component Repair & Engineering Compatibility Engine
Phase 8 Hardened Implementation:
1. Re-classified component alternatives into strictly evaluated categories:
   - DROP_IN_VERIFIED: Full pinout, dropout, voltage, and stability match.
   - CONDITIONAL_ALTERNATIVE: Functional match requiring engineering review
     (e.g. capacitor ESR requirements, firmware signature overrides, switching noise).
   - INCOMPATIBLE: Pinout or electrical ratings incompatible.
2. Removed all unsupported claims of "certified drop-in compatibility".
3. Added explicit capacitor loop stability, thermal derating, and device signature warnings.
4. Enforced strict pre-power safety checks: NEVER prescribe energizing a board
   when short-circuit or regulator punch-through conditions remain unresolved.
"""

from typing import List, Dict, Any, Optional
from ai_engine.digital_twin.component_database import ComponentDataset

# Initialize RE-ECD Dataset Loader
_component_db = ComponentDataset()

# Grounded Component Compatibility Cross-Reference Matrix
COMPATIBILITY_MATRIX: Dict[str, List[Dict[str, Any]]] = {
    "AMS1117-5.0": [
        {
            "part_number": "LM1117-5.0",
            "manufacturer": "Texas Instruments",
            "package": "SOT-223 / TO-252",
            "compatibility_classification": "CONDITIONAL_ALTERNATIVE",
            "pin_compatible": True,
            "pinout_mapping": "Pin 1: ADJ/GND, Pin 2: VOUT (Tab), Pin 3: VIN",
            "dropout_voltage_mv": 1200,
            "max_current_ma": 800,
            "capacitor_stability": "STABILITY WARNING: Requires output capacitor ESR between 0.15 Ohm and 0.5 Ohm (Tantalum or Aluminum Electrolytic). Do NOT use ultra-low-ESR ceramic MLCCs directly on VOUT without a series damping resistor (0.22 Ohm) as phase margin degradation causes 100kHz-1MHz loop oscillation.",
            "thermal_derating": "SOT-223 package Rtheta_JA ~65 C/W on 2-layer PCB. Continuous power dissipation PD = (VIN - 5.0) * ILOAD must stay below 1.2W at 25C ambient.",
            "engineering_caveats": "Matches pinout and nominal voltage. Bench engineer must verify that output filter capacitor meets minimum ESR requirement.",
            "engineering_review_required": True
        },
        {
            "part_number": "NCP1117ST50T3G",
            "manufacturer": "ON Semiconductor",
            "package": "SOT-223",
            "compatibility_classification": "CONDITIONAL_ALTERNATIVE",
            "pin_compatible": True,
            "pinout_mapping": "Pin 1: ADJ/GND, Pin 2: VOUT (Tab), Pin 3: VIN",
            "dropout_voltage_mv": 1070,
            "max_current_ma": 1000,
            "capacitor_stability": "Requires minimum 10uF tantalum or electrolytic output capacitor with ESR > 0.2 Ohm.",
            "thermal_derating": "Thermal shutdown at 175C die temperature.",
            "engineering_caveats": "Higher output current capability (1.0A). Footprint matched.",
            "engineering_review_required": True
        },
        {
            "part_number": "AP1117E50G-13",
            "manufacturer": "Diodes Incorporated",
            "package": "SOT-223",
            "compatibility_classification": "CONDITIONAL_ALTERNATIVE",
            "pin_compatible": True,
            "pinout_mapping": "Pin 1: ADJ/GND, Pin 2: VOUT (Tab), Pin 3: VIN",
            "dropout_voltage_mv": 1300,
            "max_current_ma": 1000,
            "capacitor_stability": "Requires output capacitor ESR between 0.15 Ohm and 0.5 Ohm.",
            "thermal_derating": "Standard SOT-223 thermal limits.",
            "engineering_caveats": "Standard industrial LDO replacement.",
            "engineering_review_required": True
        }
    ],
    "AMS1117-3.3": [
        {
            "part_number": "TLV1117-33IDCYR",
            "manufacturer": "Texas Instruments",
            "package": "SOT-223",
            "compatibility_classification": "DROP_IN_VERIFIED",
            "pin_compatible": True,
            "pinout_mapping": "Pin 1: GND, Pin 2: VOUT (Tab), Pin 3: VIN",
            "dropout_voltage_mv": 1200,
            "max_current_ma": 800,
            "capacitor_stability": "CERAMIC COMPATIBLE: Stable with 0.1uF to 10uF standard ceramic output capacitors.",
            "thermal_derating": "Standard SOT-223 thermal dissipation rules apply.",
            "engineering_caveats": "Exact drop-in replacement. Directly supports modern MLCC ceramic output capacitors.",
            "engineering_review_required": False
        },
        {
            "part_number": "LM1117-3.3",
            "manufacturer": "Texas Instruments",
            "package": "SOT-223",
            "compatibility_classification": "CONDITIONAL_ALTERNATIVE",
            "pin_compatible": True,
            "pinout_mapping": "Pin 1: GND, Pin 2: VOUT (Tab), Pin 3: VIN",
            "dropout_voltage_mv": 1200,
            "max_current_ma": 800,
            "capacitor_stability": "Requires tantalum or electrolytic output capacitor with ESR 0.15 - 0.5 Ohm.",
            "thermal_derating": "Maximum input voltage 15V.",
            "engineering_caveats": "Ensure output decoupling capacitor is not zero-ESR ceramic.",
            "engineering_review_required": True
        }
    ],
    "LM7805": [
        {
            "part_number": "L7805CV",
            "manufacturer": "STMicroelectronics",
            "package": "TO-220",
            "compatibility_classification": "DROP_IN_VERIFIED",
            "pin_compatible": True,
            "pinout_mapping": "Pin 1: INPUT, Pin 2: GND, Pin 3: OUTPUT",
            "dropout_voltage_mv": 2000,
            "max_current_ma": 1500,
            "capacitor_stability": "Standard linear architecture; stable with 0.33uF input / 0.1uF output ceramic caps.",
            "thermal_derating": "TO-220 with heatsink supports up to 15W dissipation. Unheatsinked limit is ~1.5W.",
            "engineering_caveats": "Exact drop-in replacement for through-hole 5V linear regulation.",
            "engineering_review_required": False
        },
        {
            "part_number": "TSR 1-2450",
            "manufacturer": "TRACO Power",
            "package": "SIP-3",
            "compatibility_classification": "CONDITIONAL_ALTERNATIVE",
            "pin_compatible": True,
            "pinout_mapping": "Pin 1: INPUT, Pin 2: GND, Pin 3: OUTPUT",
            "dropout_voltage_mv": 0,
            "max_current_ma": 1000,
            "capacitor_stability": "Switching buck regulator; no minimum ESR required.",
            "thermal_derating": ">90% efficiency eliminates need for external heatsink.",
            "engineering_caveats": "SWITCHING NOISE CAVEAT: Buck switching topology introduces 30-50mVpp high-frequency ripple. Not recommended if 5V rail powers sensitive 10-bit/12-bit ADC analog reference without post-filtering LC network.",
            "engineering_review_required": True
        }
    ],
    "LP2985-33DBVR": [
        {
            "part_number": "TPS79933DDCR",
            "manufacturer": "Texas Instruments",
            "package": "SOT-23-5",
            "compatibility_classification": "DROP_IN_VERIFIED",
            "pin_compatible": True,
            "pinout_mapping": "Pin 1: IN, Pin 2: GND, Pin 3: EN, Pin 4: NR/BYPASS, Pin 5: OUT",
            "dropout_voltage_mv": 175,
            "max_current_ma": 200,
            "capacitor_stability": "Stable with low-ESR ceramic capacitors (0.1uF to 2.2uF).",
            "thermal_derating": "Ultra-low dropout minimizes internal heat dissipation.",
            "engineering_caveats": "Direct replacement with identical 5-pin SOT-23 layout.",
            "engineering_review_required": False
        }
    ],
    "ATmega328P": [
        {
            "part_number": "ATmega328P-PU",
            "manufacturer": "Microchip Technology",
            "package": "DIP-28",
            "compatibility_classification": "DROP_IN_VERIFIED",
            "pin_compatible": True,
            "pinout_mapping": "Exact DIP-28 socket pinout matched",
            "dropout_voltage_mv": 0,
            "max_current_ma": 50,
            "capacitor_stability": "N/A (Microcontroller)",
            "thermal_derating": "Industrial operating range -40C to 85C.",
            "engineering_caveats": "Requires Optiboot bootloader flashing via 6-pin ICSP header before USB programming.",
            "engineering_review_required": False
        },
        {
            "part_number": "ATmega88PA-PU",
            "manufacturer": "Microchip Technology",
            "package": "DIP-28",
            "compatibility_classification": "CONDITIONAL_ALTERNATIVE",
            "pin_compatible": True,
            "pinout_mapping": "Exact DIP-28 socket pinout matched",
            "dropout_voltage_mv": 0,
            "max_current_ma": 50,
            "capacitor_stability": "N/A",
            "thermal_derating": "Standard DIP-28 thermal limits.",
            "engineering_caveats": "SIGNATURE MISMATCH CAVEAT: Device signature is 0x1E 0x93 0x0F (vs 0x1E 0x95 0x0F for 328P). Standard Arduino IDE / avrdude will reject upload without -F flag or custom boards.txt definition. Flash memory is restricted to 8KB (vs 32KB).",
            "engineering_review_required": True
        }
    ],
    "CH340G": [
        {
            "part_number": "CH340C",
            "manufacturer": "WCH",
            "package": "SOP-16",
            "compatibility_classification": "CONDITIONAL_ALTERNATIVE",
            "pin_compatible": True,
            "pinout_mapping": "SOP-16 pinout matched (Pins 7/8 internal oscillator)",
            "dropout_voltage_mv": 0,
            "max_current_ma": 30,
            "capacitor_stability": "Requires 0.1uF VCC decoupling capacitor close to pin 16.",
            "thermal_derating": "Standard SOP-16 thermal limits.",
            "engineering_caveats": "CLOCK CAVEAT: Features integrated internal clock oscillator. External 12MHz crystal between pins 7 and 8 is unnecessary and can be removed or left unpopulated.",
            "engineering_review_required": True
        }
    ]
}

# Repair Complexity Classification
PACKAGE_COMPLEXITY_MAP = {
    "DIP-28": ("Novice (Through-Hole / Socket Extraction)", 10),
    "TO-220": ("Novice (Through-Hole Desoldering)", 10),
    "Radial Can THT": ("Novice (Through-Hole Desoldering)", 8),
    "SOT-223": ("Intermediate (Standard Hot-Air SMD Rework)", 15),
    "SOT-23": ("Intermediate (Precision SMD Iron Rework)", 12),
    "SOT-23-5": ("Intermediate (Precision SMD Iron Rework)", 12),
    "0805": ("Intermediate (SMD Tweezers / Chisel Iron)", 10),
    "1206": ("Intermediate (SMD Tweezers / Chisel Iron)", 10),
    "SMA": ("Intermediate (Standard SMD Rework)", 12),
    "HC-49/US SMD": ("Intermediate (Standard SMD Rework)", 12),
    "SOP-16": ("Intermediate (Standard SMD Rework)", 15),
    "SSOP-28": ("Advanced (Fine-Pitch SMD / Drag Soldering)", 25),
    "TQFP-32": ("Advanced (Fine-Pitch SMD / Drag Soldering)", 25),
    "TQFP-100": ("Advanced (Fine-Pitch 0.5mm Quad Flat Pack)", 35),
    "QFN-28": ("Advanced (Hot Air Rework with Thermal Pad)", 30),
    "QFN-32": ("Advanced (Hot Air Rework with Thermal Pad)", 30),
    "QFN-56": ("Advanced (Exposed Belly Ground Pad Rework)", 35),
    "Castellated Module (38-pin)": ("Advanced (Multi-Pad Hot Air / Soldering Station)", 30)
}

EQUIPMENT_BY_DIFFICULTY = {
    "Novice": [
        "Temperature-controlled soldering iron (350°C)",
        "Desoldering pump (solder sucker) / IC puller tool",
        "Lead-free Sn99.3Cu0.7 or Sn63Pb37 eutectic solder wire",
        "RMA No-Clean Rosin Flux pen",
        "Digital Multimeter (continuity & diode mode)"
    ],
    "Intermediate": [
        "Hot air rework station (340°C - 360°C, 35-45 L/min air flow)",
        "Fine curved anti-static ESD tweezers (Vetus ESD-15)",
        "RMA No-Clean gel flux (Amtech NC-559 or equivalent)",
        "Desoldering copper braid / wick (2.0mm)",
        "PCB pre-heater or silicone thermal rework mat",
        "Digital Multimeter with needle probes"
    ],
    "Advanced": [
        "Temperature-calibrated hot air rework station with 8mm angled nozzle",
        "Stereo boom inspection microscope (7x - 45x magnification)",
        "Fine-point soldering iron (knife / chisel cartridge tip, e.g. T12-K / C245)",
        "High-viscosity tacky soldering flux (syringe dispensed)",
        "Copper desoldering braid (1.5mm) with flux core",
        "0.2mm low-melting solder wire for drag soldering",
        "Laboratory DC power supply with precision 1mA current limiting clamp"
    ]
}


class IntelligentRepairAssistant:
    def __init__(self):
        self.db = _component_db

    def evaluate_repair_strategy(
        self, 
        affected_component: str, 
        current_life_index: int, 
        severity: str
    ) -> Dict[str, Any]:
        """
        Synthesizes component-specific compatibility, post-repair health projection,
        repair difficulty rating, required equipment, and validation testing steps.
        Enforces pre-power isolation and short-circuit verification rules.
        """
        clean_key = affected_component
        alternatives = []

        # 1. Match against compatibility matrix
        for key in COMPATIBILITY_MATRIX:
            if key.upper() in clean_key.upper() or clean_key.upper() in key.upper():
                alternatives = COMPATIBILITY_MATRIX[key]
                clean_key = key
                break

        # 2. Query RE-ECD component dataset for verified datasheet properties
        db_match = self.db.query(clean_key)
        package_name = "SOT-223"
        safe_temp_str = "340°C - 360°C"
        flux_recommendation = "RMA No-Clean Rosin Flux"
        max_dwell = 15

        if db_match and db_match.get("is_verified_spec"):
            package_name = db_match.get("package", "SOT-223")
            rework = db_match.get("rework_protocol", {})
            safe_temps = rework.get("safe_temperature_c", [340, 360])
            safe_temp_str = f"{safe_temps[0]}°C - {safe_temps[1]}°C"
            flux_recommendation = rework.get("flux_recommendation", "RMA No-Clean Rosin Flux")
            max_dwell = rework.get("max_dwell_time_seconds", 15)

        # 3. Fallback alternative if not in specific matrix
        if not alternatives:
            alternatives = [
                {
                    "part_number": f"Standard JEDEC Replacement for {clean_key}",
                    "manufacturer": "EIA / JEDEC Generic",
                    "package": package_name,
                    "compatibility_classification": "CONDITIONAL_ALTERNATIVE",
                    "pin_compatible": False,
                    "pinout_mapping": "Pinout unconfirmed; consult manufacturer datasheet",
                    "dropout_voltage_mv": 0,
                    "max_current_ma": 0,
                    "capacitor_stability": "Requires manual engineering review of circuit schematic.",
                    "thermal_derating": "Verify PCB copper thermal dissipation area.",
                    "engineering_caveats": "Generic entry. Verify pin 1 polarity, voltage tolerance, and thermal pad geometry prior to soldering.",
                    "engineering_review_required": True
                }
            ]

        # 4. Determine repair difficulty & time
        difficulty_desc = "Intermediate (Standard Hot-Air SMD Rework)"
        est_time = 15
        for pkg, (diff, tm) in PACKAGE_COMPLEXITY_MAP.items():
            if pkg.upper() in package_name.upper():
                difficulty_desc = diff
                est_time = tm
                break

        diff_tier = "Intermediate"
        if "Novice" in difficulty_desc:
            diff_tier = "Novice"
        elif "Advanced" in difficulty_desc:
            diff_tier = "Advanced"

        equipment = EQUIPMENT_BY_DIFFICULTY[diff_tier]

        # 5. Formulate critical isolation rule
        isolation_rule = None
        if any(reg in clean_key.upper() for reg in ["AMS1117", "7805", "REGULATOR", "LDO"]):
            isolation_rule = (
                "SAFETY-CRITICAL ISOLATION RULE: De-energize board completely. Measure DC cold resistance across "
                "5V/3.3V VCC output rail and GND prior to applying power. If reading is <100 Ohms, "
                "DO NOT APPLY POWER. Isolate downstream MCU pins or desolder regulator output pin before power-up "
                "to prevent catastrophic silicon overvoltage punch-through."
            )
        elif any(ic in clean_key.upper() for ic in ["ATMEGA", "ESP32", "RP2040"]):
            isolation_rule = (
                "STATIC SAFEGUARD RULE: Component contains sensitive CMOS silicon gates. Maintain ESD wrist strap "
                "connected to earth ground. Do not apply voltage exceeding VCC + 0.3V to any GPIO."
            )

        # 6. Calculate projected recovery score
        penalty_recovered = 38 if severity == "Critical" else (22 if severity == "High" else 15)
        projected_life_index = min(96, current_life_index + penalty_recovered)

        # 7. Step-by-Step Surgical Rework Protocol
        checklist = [
            f"1. De-energize & Discharge: Disconnect all USB and external barrel jacks. Confirm 0.00V on all bulk filter capacitors.",
            f"2. Thermal Preparation: Preheat PCB underside to 100°C-120°C if ground plane is heavy. Apply {flux_recommendation} generously.",
            f"3. Component Rework: Use hot air at {safe_temp_str} with gentle circular motion. Dwell limit strictly <= {max_dwell} seconds.",
            f"4. Pad Dressing & Coplanarity Check: Clean pads with copper wick and 99.8% Isopropyl Alcohol (IPA); inspect under magnification.",
            f"5. Solder Replacement: Align replacement ({alternatives[0]['part_number']}) verifying Pin 1 index dot. Reflow until solder fillets form concave menisci.",
            f"6. Cold Impedance Verification: Probe DC resistance between VCC/VOUT and GND. Must be > 500 Ohms before powering up.",
            f"7. Current-Clamped Power-Up: Power from lab bench supply set to 500mA current clamp; verify idle draw remains nominal (<120mA).",
            f"8. Electrical Rail Verification: Verify rail with calibrated DMM; confirm strictly within ±2.5% tolerance.",
            f"9. Bus & Functional Loopback: Run firmware self-test to certify complete operational resurrection."
        ]

        # Compatibility summary formatted for frontend
        formatted_alts = []
        for alt in alternatives:
            formatted_alts.append({
                "part_number": alt["part_number"],
                "manufacturer": alt["manufacturer"],
                "package": alt["package"],
                "compatibility_pct": 100 if alt["compatibility_classification"] == "DROP_IN_VERIFIED" else 85,
                "compatibility_classification": alt["compatibility_classification"],
                "pin_compatible": alt["pin_compatible"],
                "pinout_mapping": alt.get("pinout_mapping", "N/A"),
                "max_current": f"{alt.get('max_current_ma', 800)}mA",
                "notes": f"[{alt['compatibility_classification']}] {alt.get('capacitor_stability', '')} {alt.get('engineering_caveats', '')}".strip()
            })

        return {
            "target_component": clean_key,
            "current_life_index": current_life_index,
            "projected_life_index_post_repair": projected_life_index,
            "life_index_gain": projected_life_index - current_life_index,
            "difficulty_rating": difficulty_desc,
            "difficulty_tier": diff_tier,
            "estimated_rework_time_minutes": est_time,
            "equipment_required": equipment,
            "isolation_rule": isolation_rule,
            "safe_temperature_range": safe_temp_str,
            "compatible_alternatives": formatted_alts,
            "verification_checklist": checklist,
            "feasibility_assessment": f"Feasibility: {difficulty_desc} (Subject to bench impedance checks)",
            "rework_protocol": {
                "safe_temp": safe_temp_str,
                "max_dwell_sec": max_dwell,
                "flux": flux_recommendation
            }
        }
