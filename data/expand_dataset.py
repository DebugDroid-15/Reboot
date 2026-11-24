import json
import os
import sys

# Ensure root in path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from data.dataset_manager import ComponentDatasetManager

def run_expansion():
    mgr = ComponentDatasetManager("data/reboot_component_dataset.json")

    new_comps = [
        {
            "component_id": "RE-ECD-023",
            "part_number": "ESP8266-12F",
            "manufacturer_ref": "Espressif Systems",
            "category": "SoC / RF",
            "subsystem": "Communication Subsystem",
            "functional_role": "Wi-Fi 802.11 b/g/n Transceiver & 32-bit Tensilica MCU",
            "package": {"standard_name": "SMD Castellated Module", "mounting_type": "SMD", "pin_count": 16},
            "electrical_specs": {"voltage_nominal_v": 3.3, "voltage_range_v": "3.0V - 3.6V", "max_current_ma": 215, "criticality_weight": 3.8, "power_dissipation_mw": 800},
            "absolute_maximum_ratings": {"vcc_max_v": 3.6, "io_max_voltage_v": 3.6, "storage_temp_c": "-40C to 125C", "max_rf_tx_power_dbm": 20},
            "pin_configuration": ["VCC (3.3V)", "GND", "TXD0", "RXD0", "GPIO0 (Boot)", "GPIO2", "GPIO15", "CH_PD (Enable)", "RST", "ADC0"],
            "visual_features": {"package_shape": "Castellated Edge Can", "typical_markings": ["ESP8266MOD", "AI-THINKER"]},
            "failure_modes": [{"code": "FM-ESP-01", "description": "RF PA Overheating / 5V Overvoltage Burnout", "electrical_verification": "Measure VCC rail to GND; confirm 3.3V. If 5V was applied, chip is destroyed.", "severity": "Critical"}],
            "rework_protocol": {"safe_temperature_range_c": [330, 350], "recommended_nozzle_mm": 12, "flux_type": "No-Clean RMA Tack"},
            "provenance": {"source": "Espressif ESP8266EX Datasheet v6.6", "license": "Public Technical Reference"},
            "salvage_value_usd": 1.80
        },
        {
            "component_id": "RE-ECD-024",
            "part_number": "MCP2515",
            "manufacturer_ref": "Microchip Technology",
            "category": "IC",
            "subsystem": "Communication Subsystem",
            "functional_role": "Stand-Alone CAN Controller with SPI Interface",
            "package": {"standard_name": "SOIC-18 / DIP-18", "mounting_type": "Mixed", "pin_count": 18},
            "electrical_specs": {"voltage_nominal_v": 5.0, "voltage_range_v": "2.7V - 5.5V", "max_current_ma": 10, "criticality_weight": 3.0, "power_dissipation_mw": 500},
            "absolute_maximum_ratings": {"vcc_max_v": 7.0, "io_max_voltage_v": 6.0, "storage_temp_c": "-65C to 150C"},
            "pin_configuration": ["VCC", "GND", "CS (Chip Select)", "SO (MISO)", "SI (MOSI)", "SCK", "INT (Interrupt)", "CANSTAT", "OSC1", "OSC2"],
            "visual_features": {"package_shape": "Dual In-Line 18 Pin", "typical_markings": ["MCP2515-I/SO", "MICROCHIP"]},
            "failure_modes": [{"code": "FM-CAN-01", "description": "SPI Communication Lockup / Bus Transceiver Overload", "electrical_verification": "Probe SCK and CS lines during SPI transfer; verify clock pulses to GND.", "severity": "High"}],
            "rework_protocol": {"safe_temperature_range_c": [320, 340], "recommended_nozzle_mm": 8, "flux_type": "Rosin-based Lead-Free"},
            "provenance": {"source": "Microchip MCP2515 Stand-Alone CAN Controller Datasheet DS21801G", "license": "Public Technical Reference"},
            "salvage_value_usd": 1.95
        },
        {
            "component_id": "RE-ECD-025",
            "part_number": "DS3231",
            "manufacturer_ref": "Analog Devices / Maxim Integrated",
            "category": "IC",
            "subsystem": "Processing Subsystem",
            "functional_role": "Extremely Accurate I2C Real-Time Clock with TCXO",
            "package": {"standard_name": "SOIC-16 (300 mil)", "mounting_type": "SMD", "pin_count": 16},
            "electrical_specs": {"voltage_nominal_v": 3.3, "voltage_range_v": "2.3V - 5.5V", "max_current_ma": 0.2, "criticality_weight": 2.5, "power_dissipation_mw": 200},
            "absolute_maximum_ratings": {"vcc_max_v": 6.5, "vbat_max_v": 5.5, "storage_temp_c": "-40C to 85C"},
            "pin_configuration": ["VCC", "GND", "VBAT", "SDA", "SCL", "SQW/INT", "32kHz Out", "RST"],
            "visual_features": {"package_shape": "Wide Body SOIC-16", "typical_markings": ["DS3231SN", "DALLAS"]},
            "failure_modes": [{"code": "FM-RTC-01", "description": "I2C Bus Jamming / VBAT Coin Cell Depletion", "electrical_verification": "Measure VBAT pin (>2.8V nominal) and verify 4.7k pullup resistors on SDA/SCL lines.", "severity": "Medium"}],
            "rework_protocol": {"safe_temperature_range_c": [310, 330], "recommended_nozzle_mm": 6, "flux_type": "No-Clean"},
            "provenance": {"source": "Maxim DS3231 Extremely Accurate I2C-Integrated RTC/TCXO/Crystal Datasheet", "license": "Public Technical Reference"},
            "salvage_value_usd": 2.20
        },
        {
            "component_id": "RE-ECD-026",
            "part_number": "ULN2003A",
            "manufacturer_ref": "Texas Instruments",
            "category": "Transistor Array",
            "subsystem": "Input/Output Subsystem",
            "functional_role": "7-Channel High-Voltage High-Current Darlington Transistor Array",
            "package": {"standard_name": "DIP-16 / SOIC-16", "mounting_type": "Mixed", "pin_count": 16},
            "electrical_specs": {"voltage_nominal_v": 50.0, "voltage_range_v": "0V - 50V Collector", "max_current_ma": 500, "criticality_weight": 2.2, "power_dissipation_mw": 1000},
            "absolute_maximum_ratings": {"vce_max_v": 50.0, "ic_peak_ma": 500, "storage_temp_c": "-65C to 150C"},
            "pin_configuration": ["1B-7B (Base Inputs)", "1C-7C (Collector Outputs)", "COM (Flyback Diode Cathode)", "GND (Emitters)"],
            "visual_features": {"package_shape": "Narrow 16 Pin Strip", "typical_markings": ["ULN2003A", "TI logo"]},
            "failure_modes": [{"code": "FM-ULN-01", "description": "Darlington Stage Collector-Emitter Short Circuit (Inductive Flyback)", "electrical_verification": "Measure resistance from output collector pins to GND; <5 ohms indicates punched through transistor.", "severity": "High"}],
            "rework_protocol": {"safe_temperature_range_c": [330, 350], "recommended_nozzle_mm": 10, "flux_type": "RMA Tack"},
            "provenance": {"source": "TI ULN2003A High-Voltage High-Current Darlington Transistor Arrays SLRS027P", "license": "Public Technical Reference"},
            "salvage_value_usd": 0.65
        },
        {
            "component_id": "RE-ECD-027",
            "part_number": "L298N",
            "manufacturer_ref": "STMicroelectronics",
            "category": "Driver IC",
            "subsystem": "Power Subsystem",
            "functional_role": "Dual Full-Bridge High-Current High-Voltage Motor Driver",
            "package": {"standard_name": "Multiwatt-15", "mounting_type": "Through-Hole Power", "pin_count": 15},
            "electrical_specs": {"voltage_nominal_v": 12.0, "voltage_range_v": "4.5V - 46V", "max_current_ma": 2000, "criticality_weight": 3.2, "power_dissipation_mw": 25000},
            "absolute_maximum_ratings": {"vs_max_v": 50.0, "vss_logic_v": 7.0, "io_peak_current_a": 2.5, "operating_temp_c": "-25C to 130C"},
            "pin_configuration": ["OUTPUT 1-4", "INPUT 1-4", "ENABLE A & B", "VSS Logic", "VS Motor Power", "GND", "Current Sense A & B"],
            "visual_features": {"package_shape": "Vertical Tab Metal Multiwatt", "typical_markings": ["L298N", "ST"]},
            "failure_modes": [{"code": "FM-MOT-01", "description": "H-Bridge Shoot-Through / Internal Power BJT Thermal Destruction", "electrical_verification": "Measure resistance between VS and OUT pins. Low impedance (<10 ohms) confirms blown output stage.", "severity": "Critical"}],
            "rework_protocol": {"safe_temperature_range_c": [350, 370], "recommended_nozzle_mm": 15, "flux_type": "High-Activity Rosin"},
            "provenance": {"source": "ST L298 Dual Full-Bridge Driver Datasheet DocID1773", "license": "Public Technical Reference"},
            "salvage_value_usd": 2.10
        },
        {
            "component_id": "RE-ECD-028",
            "part_number": "NE555P",
            "manufacturer_ref": "Texas Instruments",
            "category": "IC",
            "subsystem": "Processing Subsystem",
            "functional_role": "Precision General-Purpose Timing IC & Multivibrator",
            "package": {"standard_name": "DIP-8 / SOIC-8", "mounting_type": "Mixed", "pin_count": 8},
            "electrical_specs": {"voltage_nominal_v": 5.0, "voltage_range_v": "4.5V - 16V", "max_current_ma": 200, "criticality_weight": 1.8, "power_dissipation_mw": 600},
            "absolute_maximum_ratings": {"vcc_max_v": 18.0, "output_current_ma": 225, "storage_temp_c": "-65C to 150C"},
            "pin_configuration": ["1: GND", "2: TRIG", "3: OUT", "4: RESET", "5: CONT", "6: THRES", "7: DISCH", "8: VCC"],
            "visual_features": {"package_shape": "Compact 8 Pin DIP", "typical_markings": ["NE555P", "TI"]},
            "failure_modes": [{"code": "FM-555-01", "description": "Comparator Overvoltage Punch-Through / Output Latchup", "electrical_verification": "Measure VCC to GND resistance (>500k ohms) and verify square wave toggle at Pin 3.", "severity": "Medium"}],
            "rework_protocol": {"safe_temperature_range_c": [320, 340], "recommended_nozzle_mm": 6, "flux_type": "No-Clean"},
            "provenance": {"source": "TI NE555 Precision Timers Datasheet SLOS094H", "license": "Public Technical Reference"},
            "salvage_value_usd": 0.35
        },
        {
            "component_id": "RE-ECD-029",
            "part_number": "BME280",
            "manufacturer_ref": "Bosch Sensortec",
            "category": "Sensor",
            "subsystem": "Input/Output Subsystem",
            "functional_role": "Digital Humidity, Pressure and Temperature Sensor (I2C/SPI)",
            "package": {"standard_name": "LGA-8 (2.5x2.5mm)", "mounting_type": "SMD Fine Pitch", "pin_count": 8},
            "electrical_specs": {"voltage_nominal_v": 3.3, "voltage_range_v": "1.71V - 3.6V", "max_current_ma": 0.0036, "criticality_weight": 2.0, "power_dissipation_mw": 50},
            "absolute_maximum_ratings": {"vdd_max_v": 4.25, "vddio_max_v": 4.25, "storage_temp_c": "-40C to 85C"},
            "pin_configuration": ["GND", "CSB", "SDI (SDA)", "SCK (SCL)", "SDO (ADDR)", "VDDIO", "GND", "VDD"],
            "visual_features": {"package_shape": "Metallic Top Cavity LGA", "typical_markings": ["UP", "QR Dot"]},
            "failure_modes": [{"code": "FM-BME-01", "description": "MEMS Diaphragm Stiction / I2C Address Line Float", "electrical_verification": "Check I2C communication on 0x76 or 0x77 address. Verify 3.3V VDD.", "severity": "Medium"}],
            "rework_protocol": {"safe_temperature_range_c": [280, 300], "recommended_nozzle_mm": 4, "flux_type": "Ultra-Low Residue"},
            "provenance": {"source": "Bosch Sensortec BME280 Combined humidity and pressure sensor BST-BME280-DS002", "license": "Public Technical Reference"},
            "salvage_value_usd": 2.85
        },
        {
            "component_id": "RE-ECD-030",
            "part_number": "W25Q64JV",
            "manufacturer_ref": "Winbond Electronics",
            "category": "IC",
            "subsystem": "Processing Subsystem",
            "functional_role": "64M-Bit 3V Serial NOR Flash Memory with Dual/Quad SPI",
            "package": {"standard_name": "SOIC-8 (208 mil)", "mounting_type": "SMD", "pin_count": 8},
            "electrical_specs": {"voltage_nominal_v": 3.3, "voltage_range_v": "2.7V - 3.6V", "max_current_ma": 25, "criticality_weight": 2.8, "power_dissipation_mw": 300},
            "absolute_maximum_ratings": {"vcc_max_v": 4.6, "io_max_voltage_v": 4.6, "storage_temp_c": "-65C to 150C"},
            "pin_configuration": ["1: /CS", "2: DO (IO1)", "3: /WP (IO2)", "4: GND", "5: DI (IO0)", "6: CLK", "7: /HOLD (IO3)", "8: VCC"],
            "visual_features": {"package_shape": "SOIC-8 Wide Body", "typical_markings": ["25Q64JVSIQ", "WINBOND"]},
            "failure_modes": [{"code": "FM-FLS-01", "description": "SPI Flash Endurance Exhaustion / Charge Loss / 5V Overvoltage", "electrical_verification": "Read JEDEC ID via SPI command 0x9F (expect EF 40 17). Confirm VCC <= 3.6V.", "severity": "High"}],
            "rework_protocol": {"safe_temperature_range_c": [320, 340], "recommended_nozzle_mm": 6, "flux_type": "No-Clean RMA"},
            "provenance": {"source": "Winbond W25Q64JV 3V 64M-Bit Serial NOR Flash Memory with Dual/Quad SPI Datasheet Rev J", "license": "Public Technical Reference"},
            "salvage_value_usd": 0.95
        }
    ]

    for c in new_comps:
        ok, msg = mgr.ingest_record(c)
        print(f"Ingested {c['part_number']}: {ok} ({msg})")

    print(f"\nSUCCESS: Dataset now contains {len(mgr.data['components'])} verified component records.")

if __name__ == "__main__":
    run_expansion()
