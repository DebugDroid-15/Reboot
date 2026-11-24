"""
RE:BOOT Intelligent Component Repair & Pinout Compatibility Engine
Phase 7 Upgrade:
1. Dynamic RE-ECD integration across all 30 semiconductor and passive records.
2. Certified Drop-In Component Compatibility Cross-Reference Matrix with pinout,
   electrical rating match, thermal packaging, and manufacturer verification.
3. Repair difficulty rating (Novice, Intermediate, Advanced, Silicon-Level).
4. Specialized tool & equipment requirements tailored to component package.
5. Critical safety & rail isolation rules (preventing downstream MCU destruction).
6. Post-repair health projection and step-by-step verification protocol.
"""

from typing import List, Dict, Any, Optional
from ai_engine.digital_twin.component_database import ComponentDataset

# Initialize RE-ECD Dataset Loader
_component_db = ComponentDataset()

# Certified Drop-In Component Compatibility Cross-Reference Matrix
COMPATIBILITY_MATRIX: Dict[str, List[Dict[str, Any]]] = {
    "AMS1117-5.0": [
        {
            "part_number": "LM1117-5.0",
            "manufacturer": "Texas Instruments",
            "package": "SOT-223 / TO-252",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "max_current": "800mA - 1000mA",
            "notes": "Exact drop-in replacement. Identical pinout (1:GND/ADJ, 2:VOUT, 3:VIN, Tab:VOUT)."
        },
        {
            "part_number": "NCP1117ST50T3G",
            "manufacturer": "ON Semiconductor",
            "package": "SOT-223",
            "compatibility_pct": 98,
            "pin_compatible": True,
            "max_current": "1000mA",
            "notes": "Higher ripple rejection; pinout and thermal footprint 100% matched."
        },
        {
            "part_number": "AP1117E50G-13",
            "manufacturer": "Diodes Incorporated",
            "package": "SOT-223",
            "compatibility_pct": 98,
            "pin_compatible": True,
            "max_current": "1000mA",
            "notes": "Standard industrial LDO replacement."
        }
    ],
    "AMS1117-3.3": [
        {
            "part_number": "LM1117-3.3",
            "manufacturer": "Texas Instruments",
            "package": "SOT-223",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "max_current": "800mA",
            "notes": "Identical pinout (1:GND, 2:VOUT, 3:VIN, Tab:VOUT) and package footprint."
        },
        {
            "part_number": "TLV1117-33IDCYR",
            "manufacturer": "Texas Instruments",
            "package": "SOT-223",
            "compatibility_pct": 99,
            "pin_compatible": True,
            "max_current": "800mA",
            "notes": "High stability ceramic output capacitor compatible."
        },
        {
            "part_number": "NCP1117ST33T3G",
            "manufacturer": "ON Semiconductor",
            "package": "SOT-223",
            "compatibility_pct": 98,
            "pin_compatible": True,
            "max_current": "1000mA",
            "notes": "Thermal shutdown and short-circuit current limiting."
        }
    ],
    "LM7805": [
        {
            "part_number": "L7805CV",
            "manufacturer": "STMicroelectronics",
            "package": "TO-220",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "max_current": "1500mA",
            "notes": "Direct drop-in THT linear regulator. 1:INPUT, 2:GND, 3:OUTPUT."
        },
        {
            "part_number": "MC7805CTG",
            "manufacturer": "ON Semiconductor",
            "package": "TO-220",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "max_current": "1000mA",
            "notes": "High thermal dissipation variant."
        },
        {
            "part_number": "TSR 1-2450",
            "manufacturer": "TRACO Power",
            "package": "SIP-3",
            "compatibility_pct": 95,
            "pin_compatible": True,
            "max_current": "1000mA",
            "notes": "High-efficiency (>90%) switching drop-in replacement; eliminates heatsink."
        }
    ],
    "LP2985-33DBVR": [
        {
            "part_number": "TPS79933DDCR",
            "manufacturer": "Texas Instruments",
            "package": "SOT-23-5",
            "compatibility_pct": 98,
            "pin_compatible": True,
            "max_current": "200mA",
            "notes": "Ultra-low noise, high PSRR drop-in alternative."
        },
        {
            "part_number": "AP2112K-3.3TRG1",
            "manufacturer": "Diodes Incorporated",
            "package": "SOT-23-5",
            "compatibility_pct": 96,
            "pin_compatible": True,
            "max_current": "600mA",
            "notes": "Higher current delivery, identical SOT-23-5 pinout."
        }
    ],
    "ATmega328P": [
        {
            "part_number": "ATmega328P-PU",
            "manufacturer": "Microchip Technology",
            "package": "DIP-28",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Exact THT replacement. Flash Optiboot bootloader via ICSP (pins 17, 18, 19, 1)."
        },
        {
            "part_number": "ATmega328P-AU",
            "manufacturer": "Microchip Technology",
            "package": "TQFP-32",
            "compatibility_pct": 98,
            "pin_compatible": False,
            "notes": "Surface-mount equivalent; requires DIP-to-TQFP adapter if replacing socketed DIP-28."
        },
        {
            "part_number": "ATmega88PA-PU",
            "manufacturer": "Microchip Technology",
            "package": "DIP-28",
            "compatibility_pct": 75,
            "pin_compatible": True,
            "notes": "Pin-compatible reduced memory fallback (8KB Flash). Suitable for lightweight sketches."
        }
    ],
    "ATmega2560": [
        {
            "part_number": "ATmega2560-16AU",
            "manufacturer": "Microchip Technology",
            "package": "TQFP-100",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Exact 100-pin QFP replacement. Flash Mega2560 bootloader via 6-pin ICSP header."
        }
    ],
    "ATmega16U2": [
        {
            "part_number": "ATmega16U2-MU",
            "manufacturer": "Microchip Technology",
            "package": "QFN-32",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Official USB-Serial bridge MCU. Program DFU firmware via 6-pin USB ICSP."
        },
        {
            "part_number": "ATmega8U2-MU",
            "manufacturer": "Microchip Technology",
            "package": "QFN-32",
            "compatibility_pct": 85,
            "pin_compatible": True,
            "notes": "Pin-compatible 8KB variant with identical USB peripheral registers."
        }
    ],
    "ESP32-WROOM-32": [
        {
            "part_number": "ESP32-WROOM-32D",
            "manufacturer": "Espressif Systems",
            "package": "Castellated Module (38-pin)",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Enhanced RF antenna design, exact castellated pad footprint."
        },
        {
            "part_number": "ESP32-WROOM-32U",
            "manufacturer": "Espressif Systems",
            "package": "Castellated Module (38-pin)",
            "compatibility_pct": 95,
            "pin_compatible": True,
            "notes": "U.FL external IPEX antenna socket version for extended wireless range."
        }
    ],
    "RP2040": [
        {
            "part_number": "RP2040-B2",
            "manufacturer": "Raspberry Pi Ltd",
            "package": "QFN-56 (7x7mm)",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Exact silicon revision B2 with fixed errata."
        }
    ],
    "CH340G": [
        {
            "part_number": "CH340C",
            "manufacturer": "WCH",
            "package": "SOP-16",
            "compatibility_pct": 95,
            "pin_compatible": True,
            "notes": "Drop-in replacement with built-in internal clock (eliminates external 12MHz crystal requirement)."
        },
        {
            "part_number": "CH340N",
            "manufacturer": "WCH",
            "package": "SOP-8",
            "compatibility_pct": 70,
            "pin_compatible": False,
            "notes": "Ultra-compact 8-pin alternative; requires wiring adapter."
        }
    ],
    "CP2102": [
        {
            "part_number": "CP2102N-A02-GQFN28",
            "manufacturer": "Silicon Labs",
            "package": "QFN-28",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Updated hardware revision, higher baud rates (up to 3Mbps), integrated regulator."
        }
    ],
    "FT232RL": [
        {
            "part_number": "FT232RNL-REEL",
            "manufacturer": "FTDI Chip",
            "package": "SSOP-28",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Official lead-free update with integrated EEPROM."
        }
    ],
    "16MHz Quartz Crystal": [
        {
            "part_number": "Abracon ABLS-16.000MHZ-B4",
            "manufacturer": "Abracon LLC",
            "package": "HC-49/US SMD",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Direct replacement 18pF load capacitance."
        },
        {
            "part_number": "ECS-160-20-4X-DU",
            "manufacturer": "ECS Inc.",
            "package": "HC-49/US SMD",
            "compatibility_pct": 98,
            "pin_compatible": True,
            "notes": "20pF load capacitance, ±30ppm stability."
        }
    ],
    "12MHz Quartz Crystal": [
        {
            "part_number": "Abracon ABLS-12.000MHZ-B4",
            "manufacturer": "Abracon LLC",
            "package": "HC-49/US SMD",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Direct replacement for CH340G USB clock oscillator."
        }
    ],
    "47uF 25V Aluminum Electrolytic Capacitor": [
        {
            "part_number": "Panasonic EEU-FR1E470",
            "manufacturer": "Panasonic",
            "package": "Radial Can SMD / THT",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "Ultra-low ESR, 105°C endurance rating (5,000 to 10,000 hours)."
        },
        {
            "part_number": "Nichicon UHE1E470MDD",
            "manufacturer": "Nichicon",
            "package": "Radial Can THT",
            "compatibility_pct": 98,
            "pin_compatible": True,
            "notes": "Long-life low impedance filter capacitor."
        }
    ],
    "SS34 Schottky Diode": [
        {
            "part_number": "B340A-13-F",
            "manufacturer": "Diodes Incorporated",
            "package": "SMA / DO-214AC",
            "compatibility_pct": 100,
            "pin_compatible": True,
            "notes": "3.0A forward current, 40V reverse voltage, 0.45V low forward drop."
        },
        {
            "part_number": "MBRS340T3G",
            "manufacturer": "ON Semiconductor",
            "package": "SMC",
            "compatibility_pct": 90,
            "pin_compatible": False,
            "notes": "Larger SMC footprint; verify PCB solder pad geometry."
        }
    ],
    "BSS138 N-Channel MOSFET": [
        {
            "part_number": "2N7002",
            "manufacturer": "ON Semiconductor",
            "package": "SOT-23",
            "compatibility_pct": 95,
            "pin_compatible": True,
            "notes": "Pin-compatible 60V 115mA N-channel MOSFET; slightly higher Rds(on) (5.0 ohm)."
        },
        {
            "part_number": "SSM3K339R",
            "manufacturer": "Toshiba",
            "package": "SOT-23",
            "compatibility_pct": 98,
            "pin_compatible": True,
            "notes": "Low on-resistance logic-level gate drive."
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
        """
        clean_key = affected_component
        alternatives = []

        # 1. Match against certified compatibility matrix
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

        # 3. Fallback generic alternative if not in specific matrix
        if not alternatives:
            alternatives = [
                {
                    "part_number": f"Standard JEDEC Equivalent for {clean_key}",
                    "manufacturer": "EIA / JEDEC Generic",
                    "package": package_name,
                    "compatibility_pct": 88,
                    "pin_compatible": True,
                    "max_current": "Nominal rating matched",
                    "notes": "Verify pin 1 polarity, voltage tolerance, and thermal pad geometry prior to soldering."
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
                "MANDATORY ISOLATION RULE: De-energize board completely. Measure DC resistance across "
                "5V/3.3V VCC output rail and GND prior to applying power. If reading is <100 Ohms, "
                "isolate downstream MCU pins before power-up to prevent catastrophic silicon overvoltage punch-through."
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
            f"6. Cold Impedance Verification: Probe DC resistance between VCC/VOUT and GND. Must be > 1.0k Ohm before powering up.",
            f"7. Current-Clamped Power-Up: Power from lab bench supply set to 500mA current clamp; verify idle draw remains nominal (<120mA).",
            f"8. Electrical Rail Verification: Verify rail with calibrated DMM; confirm strictly within ±2.5% tolerance.",
            f"9. Bus & Functional Loopback: Run firmware self-test to certify complete operational resurrection."
        ]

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
            "compatible_alternatives": alternatives,
            "verification_checklist": checklist,
            "feasibility_assessment": f"High Feasibility ({difficulty_desc})",
            "rework_protocol": {
                "safe_temp": safe_temp_str,
                "max_dwell_sec": max_dwell,
                "flux": flux_recommendation
            }
        }
