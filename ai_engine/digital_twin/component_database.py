"""
RE:BOOT Component Knowledge Database & Catalog
Curated technical specifications, pin counts, operational limits, 
and typical failure modes for standard prototyping & edge electronics components.
"""
from typing import Dict, Any, Optional

COMPONENT_CATALOG: Dict[str, Dict[str, Any]] = {
    "ATmega328P": {
        "full_name": "Microchip / Atmel ATmega328P 8-bit AVR Microcontroller",
        "category": "MCU",
        "package": "DIP-28 / TQFP-32",
        "subsystem": "Processing",
        "voltage_nominal": "5.0V",
        "voltage_range": [1.8, 5.5],
        "max_clock": "16 MHz",
        "flash_kb": 32,
        "sram_kb": 2,
        "importance": "Critical",
        "typical_failure_modes": [
            "Overvoltage on VCC exceeding 6.0V",
            "ESD discharge on GPIO pins leading to port latch-up",
            "Clock crystal disconnection or oscillator fuse misconfiguration"
        ],
        "test_procedure": "Measure VCC pin (pin 7) to GND (pin 8) for 5.0V. Check 16MHz oscillation on XTAL1/XTAL2 with oscilloscope. Verify ISP SPI response (SCK, MISO, MOSI, RESET)."
    },
    "ATmega16U2": {
        "full_name": "Microchip / Atmel ATmega16U2 USB-to-Serial Protocol Controller",
        "category": "USB-UART",
        "package": "QFN-32",
        "subsystem": "Communication",
        "voltage_nominal": "5.0V",
        "voltage_range": [2.7, 5.5],
        "importance": "High",
        "typical_failure_modes": [
            "USB bus surge or short circuit on D+/D- lines",
            "Loss of DFU/USB-serial firmware in flash memory",
            "Cold solder joint on 12MHz crystal circuit"
        ],
        "test_procedure": "Enumerate in host OS Device Manager (VID: 0x2341). Measure 3.3V on internal USB regulator output."
    },
    "AMS1117-5.0": {
        "full_name": "AMS1117-5.0V 1A Low Dropout Linear Voltage Regulator",
        "category": "LDO",
        "package": "SOT-223",
        "subsystem": "Power",
        "voltage_nominal": "5.0V",
        "input_voltage_max": "15.0V",
        "dropout_voltage": "1.1V @ 1A",
        "importance": "Critical",
        "typical_failure_modes": [
            "Thermal runaway under high VIN - VOUT drop (>12V input with >400mA load)",
            "Output short-circuit to ground puncturing the pass transistor",
            "Excessive ESR in output capacitor causing control-loop oscillation"
        ],
        "test_procedure": "Measure VIN pin for 7-12V, measure VOUT (pin 2 and tab) for 5.0V +/- 1.5%. Verify tab thermal resistance to ground copper plane."
    },
    "AMS1117-3.3": {
        "full_name": "AMS1117-3.3V 1A Low Dropout Linear Voltage Regulator",
        "category": "LDO",
        "package": "SOT-223",
        "subsystem": "Power",
        "voltage_nominal": "3.3V",
        "input_voltage_max": "15.0V",
        "importance": "Critical",
        "typical_failure_modes": [
            "Thermal overload when powering 3.3V RF radios (ESP8266/ESP32) during TX bursts",
            "Output capacitor dry-out or degradation"
        ],
        "test_procedure": "Probe 3.3V rail under 100mA dynamic load; verify voltage remains strictly between 3.25V and 3.35V."
    },
    "16MHz Crystal": {
        "full_name": "16.000 MHz Fundamental Quartz Crystal Resonator",
        "category": "Oscillator",
        "package": "HC-49S / SMD-5032",
        "subsystem": "Processing",
        "load_capacitance": "18pF - 22pF",
        "importance": "High",
        "typical_failure_modes": [
            "Mechanical fracture from physical board drop or shock",
            "Cracked 22pF ceramic load capacitors"
        ],
        "test_procedure": "Probe XTAL2 with 10x high-impedance oscilloscope probe; verify 16MHz sine wave with >1.5Vpp amplitude."
    },
    "ESP32-WROOM-32": {
        "full_name": "Espressif Systems ESP32 Dual-Core 240MHz Wi-Fi & BLE SoC Module",
        "category": "MCU",
        "package": "Module-38 SMD",
        "subsystem": "Processing & Comm",
        "voltage_nominal": "3.3V",
        "voltage_range": [3.0, 3.6],
        "flash_kb": 4096,
        "sram_kb": 520,
        "importance": "Critical",
        "typical_failure_modes": [
            "Brownout reset loop caused by weak 3.3V supply during RF calibration (>450mA peak)",
            "Antenna impedance mismatch or severed PCB trace antenna",
            "Flash memory corruption from interrupted OTA updates"
        ],
        "test_procedure": "Monitor UART0 (115200 baud) during boot; inspect serial output for brownout detection or bootloader exceptions."
    },
    "CH340G": {
        "full_name": "WCH CH340G USB to UART Interface Bridge IC",
        "category": "USB-UART",
        "package": "SOP-16",
        "subsystem": "Communication",
        "voltage_nominal": "5.0V / 3.3V",
        "importance": "High",
        "typical_failure_modes": [
            "ESD damage on D+/D- pins",
            "Missing external 12MHz crystal clock",
            "Driver incompatibility in host operating system"
        ],
        "test_procedure": "Inspect 12MHz clock on XI/XO pins. Measure TX/RX idle high (3.3V/5V)."
    },
    "CP2102": {
        "full_name": "Silicon Labs CP2102 USB-to-UART Single-Chip Bridge",
        "category": "USB-UART",
        "package": "QFN-28",
        "subsystem": "Communication",
        "voltage_nominal": "3.3V",
        "importance": "High",
        "typical_failure_modes": [
            "Overheating of integrated 3.3V LDO if overloaded by external sensors"
        ],
        "test_procedure": "Check for 3.3V on VDD output (pin 6). Verify PC COM port enumeration."
    }
}

GENERIC_COMPONENT_RULES: Dict[str, Dict[str, Any]] = {
    "ic": {
        "subsystem": "Processing",
        "importance": "Critical",
        "description": "Integrated Circuit / Active Processing Silicon",
        "typical_test": "Check supply voltage rails across decoupling caps and verify ground continuity."
    },
    "capacitor": {
        "subsystem": "Power",
        "importance": "Medium",
        "description": "Electrolytic / Ceramic Decoupling & Bulk Energy Storage",
        "typical_test": "Inspect for bulging, ESR degradation, or DC short circuit to ground."
    },
    "resistor": {
        "subsystem": "Input/Output",
        "importance": "Low",
        "description": "Pull-up, Current Limiting or Feedback Resistor",
        "typical_test": "Measure in-circuit resistance using calibrated digital multimeter."
    },
    "connector": {
        "subsystem": "Input/Output",
        "importance": "Medium",
        "description": "Header, Terminal Block or Port Interface",
        "typical_test": "Inspect for bent pins, cold solder joints, or oxidization on contact leaves."
    },
    "diode": {
        "subsystem": "Power",
        "importance": "High",
        "description": "Reverse Polarity Protection or Flyback Diode",
        "typical_test": "Verify forward voltage drop (~0.3V Schottky, ~0.7V Silicon) and reverse block."
    },
    "transistor": {
        "subsystem": "Power",
        "importance": "Medium",
        "description": "BJT / MOSFET Power Switching Element",
        "typical_test": "Test gate/base threshold switching under load and verify drain-source off-resistance."
    },
    "inductor": {
        "subsystem": "Power",
        "importance": "Medium",
        "description": "Power Inductor for Buck/Boost Switching Regulator",
        "typical_test": "Check continuity (<1 ohm DCR) and verify absence of cracked ferrite core."
    },
    "led": {
        "subsystem": "Input/Output",
        "importance": "Low",
        "description": "Diagnostic State Indicator",
        "typical_test": "Apply 2.0V current-limited test signal across diode pins."
    }
}

def get_component_info(name: str, comp_type: str = "") -> Dict[str, Any]:
    """Retrieve detailed catalog information or intelligent generic fallback."""
    if name in COMPONENT_CATALOG:
        return COMPONENT_CATALOG[name]
    
    # Try normalized matching
    clean_name = name.replace(" ", "").replace("-", "").upper()
    for cat_name, cat_data in COMPONENT_CATALOG.items():
        if cat_name.replace(" ", "").replace("-", "").upper() in clean_name or clean_name in cat_name.replace(" ", "").replace("-", "").upper():
            return cat_data
            
    # Generic lookup
    type_key = comp_type.lower()
    if type_key in GENERIC_COMPONENT_RULES:
        return GENERIC_COMPONENT_RULES[type_key]
        
    return {
        "subsystem": "Input/Output",
        "importance": "Medium",
        "description": f"Standard electronic component ({comp_type or name})",
        "typical_test": "Verify pin continuity and absence of solder bridging."
    }
