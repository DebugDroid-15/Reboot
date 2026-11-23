DEMO_BOARDS = {
    "arduino_uno_healthy": {
        "patientId": "RB-001",
        "boardName": "Arduino Uno R3",
        "status": "Awaiting Diagnosis",
        "components": [
            {"type": "MCU", "name": "ATmega328P", "confidence": 98, "role": "Processing Unit", "status": "Healthy"},
            {"type": "LDO", "name": "AMS1117-5.0", "confidence": 96, "role": "Power Regulation", "status": "Healthy"},
            {"type": "Interface", "name": "ATmega16U2", "confidence": 94, "role": "USB Communication", "status": "Healthy"},
            {"type": "Oscillator", "name": "16MHz Crystal", "confidence": 99, "role": "Timing", "status": "Healthy"},
            {"type": "Passive", "name": "Capacitor Network", "confidence": 95, "role": "Power Filtering", "status": "Healthy"},
            {"type": "Connector", "name": "Header Pins", "confidence": 97, "role": "I/O", "status": "Healthy"}
        ],
        "totalComponents": 38,
        "subsystems": [
            {"name": "Power Subsystem", "status": "Healthy", "components": ["AMS1117-5.0", "Capacitor Network"]},
            {"name": "Processing Subsystem", "status": "Healthy", "components": ["ATmega328P", "16MHz Crystal"]},
            {"name": "Communication Subsystem", "status": "Healthy", "components": ["ATmega16U2", "USB Interface"]},
            {"name": "Input/Output Subsystem", "status": "Healthy", "components": ["Header Pins", "ADC Array"]}
        ],
        "lifeIndex": 92,
        "vitals": [
            {"name": "Power Stability", "score": 94},
            {"name": "Processing Core", "score": 96},
            {"name": "Communication", "score": 95},
            {"name": "Physical Integrity", "score": 93}
        ],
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
            "preserve": [
                "MCU (ATmega328P)",
                "PCB substrate and traces",
                "Communication circuit"
            ]
        },
        "secondLife": {
            "recommendation": "SMART AGRICULTURE NODE",
            "compatibility": 95,
            "alternative": "Industrial IoT Endpoint",
            "recoveredCapabilities": ["Processing", "Communication", "GPIO Expansion"]
        }
    },
    "arduino_uno_power_failure": {
        "patientId": "RB-002",
        "boardName": "Arduino Uno R3",
        "status": "Awaiting Diagnosis",
        "components": [
            {"type": "MCU", "name": "ATmega328P", "confidence": 98, "role": "Processing Unit", "status": "Healthy"},
            {"type": "LDO", "name": "AMS1117-5.0", "confidence": 60, "role": "Power Regulation", "status": "Critical"},
            {"type": "Interface", "name": "ATmega16U2", "confidence": 94, "role": "USB Communication", "status": "Healthy"},
            {"type": "Oscillator", "name": "16MHz Crystal", "confidence": 99, "role": "Timing", "status": "Healthy"},
            {"type": "Passive", "name": "Capacitor Network", "confidence": 55, "role": "Power Filtering", "status": "Critical"},
            {"type": "Connector", "name": "Header Pins", "confidence": 97, "role": "I/O", "status": "Healthy"}
        ],
        "totalComponents": 38,
        "subsystems": [
            {"name": "Power Subsystem", "status": "Critical", "components": ["AMS1117-5.0", "Capacitor Network"]},
            {"name": "Processing Subsystem", "status": "Healthy", "components": ["ATmega328P", "16MHz Crystal"]},
            {"name": "Communication Subsystem", "status": "Healthy", "components": ["ATmega16U2", "USB Interface"]},
            {"name": "Input/Output Subsystem", "status": "Healthy", "components": ["Header Pins", "ADC Array"]}
        ],
        "lifeIndex": 48,
        "vitals": [
            {"name": "Power Stability", "score": 30},
            {"name": "Processing Core", "score": 96},
            {"name": "Communication", "score": 95},
            {"name": "Physical Integrity", "score": 70}
        ],
        "diagnosis": {
            "observation": "Power subsystem degradation detected.",
            "affectedComponent": "AMS1117-5.0 Voltage Regulator & Capacitor Network",
            "severity": "High",
            "probability": 92,
            "reasoning": [
                "5V rail voltage sag under load.",
                "Regulator thermal shutdown signatures.",
                "Capacitor ESR significantly elevated."
            ]
        },
        "repairPlan": {
            "steps": [
                "Replace AMS1117-5.0 regulator with hot-air rework.",
                "Replace electrolytic capacitor network (47uF + 10uF).",
                "Verify 5V and 3.3V rails under 500mA load.",
                "Run MCU bootloader verification."
            ],
            "preserve": [
                "MCU (ATmega328P)",
                "PCB substrate and traces",
                "USB communication circuit",
                "Crystal oscillator"
            ]
        },
        "secondLife": {
            "recommendation": "EDUCATIONAL ELECTRONICS KIT",
            "compatibility": 70,
            "alternative": "Basic Environmental Monitor",
            "recoveredCapabilities": ["Processing", "GPIO Expansion"]
        }
    },
    "arduino_uno_comm_failure": {
        "patientId": "RB-003",
        "boardName": "Arduino Uno R3",
        "status": "Awaiting Diagnosis",
        "components": [
            {"type": "MCU", "name": "ATmega328P", "confidence": 98, "role": "Processing Unit", "status": "Healthy"},
            {"type": "LDO", "name": "AMS1117-5.0", "confidence": 96, "role": "Power Regulation", "status": "Healthy"},
            {"type": "Interface", "name": "ATmega16U2", "confidence": 45, "role": "USB Communication", "status": "Critical"},
            {"type": "Oscillator", "name": "16MHz Crystal", "confidence": 99, "role": "Timing", "status": "Healthy"},
            {"type": "Passive", "name": "Capacitor Network", "confidence": 95, "role": "Power Filtering", "status": "Healthy"},
            {"type": "Connector", "name": "Header Pins", "confidence": 97, "role": "I/O", "status": "Healthy"}
        ],
        "totalComponents": 38,
        "subsystems": [
            {"name": "Power Subsystem", "status": "Healthy", "components": ["AMS1117-5.0", "Capacitor Network"]},
            {"name": "Processing Subsystem", "status": "Healthy", "components": ["ATmega328P", "16MHz Crystal"]},
            {"name": "Communication Subsystem", "status": "Critical", "components": ["ATmega16U2", "USB Interface"]},
            {"name": "Input/Output Subsystem", "status": "Healthy", "components": ["Header Pins", "ADC Array"]}
        ],
        "lifeIndex": 55,
        "vitals": [
            {"name": "Power Stability", "score": 94},
            {"name": "Processing Core", "score": 96},
            {"name": "Communication", "score": 35},
            {"name": "Physical Integrity", "score": 80}
        ],
        "diagnosis": {
            "observation": "USB communication interface failure.",
            "affectedComponent": "ATmega16U2 USB-UART Bridge",
            "severity": "High",
            "probability": 88,
            "reasoning": [
                "USB enumeration fails on host.",
                "Device descriptor read errors.",
                "Possible firmware corruption or silicon damage."
            ]
        },
        "repairPlan": {
            "steps": [
                "Attempt DFU reprogram of ATmega16U2.",
                "If DFU fails, replace ATmega16U2 via hot-air.",
                "Verify USB enumeration and serial communication.",
                "Run loopback test on TX/RX."
            ],
            "preserve": [
                "MCU (ATmega328P)",
                "Power regulation circuit",
                "PCB substrate and traces",
                "Crystal oscillator"
            ]
        },
        "secondLife": {
            "recommendation": "STANDALONE DATA LOGGER",
            "compatibility": 65,
            "alternative": "Remote Sensor Node (via GPIO)",
            "recoveredCapabilities": ["Processing", "GPIO Expansion", "Timing"]
        }
    },
    "arduino_uno_degraded": {
        "patientId": "RB-004",
        "boardName": "Arduino Uno R3",
        "status": "Awaiting Diagnosis",
        "components": [
            {"type": "MCU", "name": "ATmega328P", "confidence": 85, "role": "Processing Unit", "status": "Warning"},
            {"type": "LDO", "name": "AMS1117-5.0", "confidence": 80, "role": "Power Regulation", "status": "Warning"},
            {"type": "Interface", "name": "ATmega16U2", "confidence": 82, "role": "USB Communication", "status": "Warning"},
            {"type": "Oscillator", "name": "16MHz Crystal", "confidence": 90, "role": "Timing", "status": "Warning"},
            {"type": "Passive", "name": "Capacitor Network", "confidence": 70, "role": "Power Filtering", "status": "Warning"},
            {"type": "Connector", "name": "Header Pins", "confidence": 88, "role": "I/O", "status": "Healthy"}
        ],
        "totalComponents": 38,
        "subsystems": [
            {"name": "Power Subsystem", "status": "Warning", "components": ["AMS1117-5.0", "Capacitor Network"]},
            {"name": "Processing Subsystem", "status": "Warning", "components": ["ATmega328P", "16MHz Crystal"]},
            {"name": "Communication Subsystem", "status": "Warning", "components": ["ATmega16U2", "USB Interface"]},
            {"name": "Input/Output Subsystem", "status": "Healthy", "components": ["Header Pins", "ADC Array"]}
        ],
        "lifeIndex": 62,
        "vitals": [
            {"name": "Power Stability", "score": 68},
            {"name": "Processing Core", "score": 70},
            {"name": "Communication", "score": 72},
            {"name": "Physical Integrity", "score": 65}
        ],
        "diagnosis": {
            "observation": "General component aging and mild degradation across subsystems.",
            "affectedComponent": "Multiple",
            "severity": "Medium",
            "probability": 75,
            "reasoning": [
                "Slightly elevated thermal signatures on MCU and regulator.",
                "Capacitor ESR moderately increased.",
                "USB interface marginal signal integrity."
            ]
        },
        "repairPlan": {
            "steps": [
                "Refresh solder joints on MCU and regulator.",
                "Replace capacitor network as preventive maintenance.",
                "Reprogram USB bridge firmware.",
                "Full functional test suite."
            ],
            "preserve": [
                "MCU (ATmega328P) - likely functional",
                "PCB substrate and traces",
                "Header pins and connectors"
            ]
        },
        "secondLife": {
            "recommendation": "COMPONENT HARVESTING",
            "compatibility": 55,
            "alternative": "E-Waste Recycling",
            "recoveredCapabilities": ["Passive Components", "Connectors", "Crystal"]
        }
    },
    "arduino_uno_unknown": {
        "patientId": "RB-005",
        "boardName": "Arduino Uno R3",
        "status": "Awaiting Diagnosis",
        "components": [
            {"type": "MCU", "name": "ATmega328P", "confidence": 60, "role": "Processing Unit", "status": "Warning"},
            {"type": "LDO", "name": "AMS1117-5.0", "confidence": 65, "role": "Power Regulation", "status": "Warning"},
            {"type": "Interface", "name": "ATmega16U2", "confidence": 30, "role": "USB Communication", "status": "Critical"},
            {"type": "Oscillator", "name": "16MHz Crystal", "confidence": 40, "role": "Timing", "status": "Critical"},
            {"type": "Passive", "name": "Capacitor Network", "confidence": 50, "role": "Power Filtering", "status": "Warning"},
            {"type": "Connector", "name": "Header Pins", "confidence": 70, "role": "I/O", "status": "Healthy"}
        ],
        "totalComponents": 38,
        "subsystems": [
            {"name": "Power Subsystem", "status": "Warning", "components": ["AMS1117-5.0", "Capacitor Network"]},
            {"name": "Processing Subsystem", "status": "Critical", "components": ["ATmega328P", "16MHz Crystal"]},
            {"name": "Communication Subsystem", "status": "Critical", "components": ["ATmega16U2", "USB Interface"]},
            {"name": "Input/Output Subsystem", "status": "Healthy", "components": ["Header Pins", "ADC Array"]}
        ],
        "lifeIndex": 28,
        "vitals": [
            {"name": "Power Stability", "score": 45},
            {"name": "Processing Core", "score": 30},
            {"name": "Communication", "score": 20},
            {"name": "Physical Integrity", "score": 55}
        ],
        "diagnosis": {
            "observation": "Severe multi-subsystem failure; root cause unclear.",
            "affectedComponent": "Multiple critical components",
            "severity": "Critical",
            "probability": 60,
            "reasoning": [
                "Low confidence detections across core components.",
                "Possible PCB fracture or severe corrosion.",
                "Requires invasive electrical testing."
            ]
        },
        "repairPlan": {
            "steps": [
                "Perform high-resolution X-ray inspection.",
                "Electrical continuity test of all nets.",
                "If MCU viable, attempt external programmer recovery.",
                "Otherwise, harvest functional passives and recycle."
            ],
            "preserve": [
                "Header pins",
                "Passive components (if tested good)",
                "Crystal (if verified)"
            ]
        },
        "secondLife": {
            "recommendation": "COMPONENT HARVESTING",
            "compatibility": 30,
            "alternative": "E-Waste Recycling",
            "recoveredCapabilities": ["Passive Components", "Connectors"]
        }
    }
}

def get_demo_board(board_type: str, condition: str = "healthy"):
    # Normalize condition alias
    clean_cond = condition.lower()
    if clean_cond in ["damaged", "power_failure", "failure"]:
        clean_cond = "power_failure"
    elif clean_cond in ["degraded", "firmware_corrupt"]:
        clean_cond = "firmware_corrupt"
    elif clean_cond in ["critical", "unknown_fault"]:
        clean_cond = "unknown_fault"
    else:
        clean_cond = "healthy"
        
    key = f"{board_type}_{clean_cond}"
    if key in DEMO_BOARDS:
        return DEMO_BOARDS[key].copy()
    
    # Fallback to general condition pattern
    for k in DEMO_BOARDS:
        if clean_cond in k:
            return DEMO_BOARDS[k].copy()
            
    return DEMO_BOARDS["arduino_uno_healthy"].copy()
