# RE:BOOT Electronics Component Dataset (RE-ECD) Specification

**Version:** 1.0.0 (Phase 2 Baseline)  
**Standard:** Open Component Telemetry & Lifecycle Format (OCTLF)  
**License Awareness:** Public Technical Datasheet Information (EIA, JEDEC, Manufacturer Open Reference Designs)

---

## 1. Schema Definition

Each component record in `reboot_component_dataset.json` adheres to the following normalized JSON schema:

```json
{
  "component_id": "STRING (Unique identifier, e.g. 'mcu_atmega328p')",
  "part_number": "STRING (Industry standard part number, e.g. 'ATmega328P')",
  "manufacturer_ref": "STRING (Original / primary manufacturer, e.g. 'Microchip Technology')",
  "category": "STRING ('MCU' | 'USB-UART' | 'LDO' | 'Oscillator' | 'Passive' | 'Connector' | 'Protection' | 'Switch' | 'Sensor')",
  "subsystem": "STRING ('Processing' | 'Power' | 'Communication' | 'Input/Output' | 'Protection')",
  "functional_role": "STRING (Architectural description)",
  "package": {
    "standard_name": "STRING (e.g. 'DIP-28', 'TQFP-32', 'SOT-223')",
    "mounting_type": "STRING ('SMD' | 'THT')",
    "pin_count": "INTEGER",
    "typical_dimensions_mm": [float, float],
    "thermal_pad_present": "BOOLEAN"
  },
  "electrical_specs": {
    "voltage_nominal_v": "FLOAT",
    "voltage_range_v": [float, float],
    "max_current_draw_ma": "FLOAT (or null)",
    "operating_temp_range_c": [float, float],
    "criticality_weight": "FLOAT (1.0 to 4.0 scale)"
  },
  "visual_features": {
    "body_color": "STRING ('Black' | 'Metallic' | 'White' | 'Brown/Beige')",
    "pin_distribution": "STRING ('Dual-in-line' | 'Perimeter-all' | 'Tab+3-Lead' | '2-Terminal')",
    "min_aspect_ratio": "FLOAT",
    "max_aspect_ratio": "FLOAT"
  },
  "failure_modes": [
    {
      "code": "STRING (e.g. 'FM-PWR-01')",
      "description": "STRING",
      "observable_symptoms": ["STRING"],
      "electrical_verification": "STRING",
      "severity": "STRING ('Critical' | 'High' | 'Medium' | 'Low')"
    }
  ],
  "rework_protocol": {
    "safe_temperature_c": [int, int],
    "preheat_temp_c": "INTEGER",
    "max_dwell_time_seconds": "INTEGER",
    "flux_recommendation": "STRING",
    "notes": "STRING"
  },
  "salvage_value_usd": "FLOAT (Estimated typical replacement/salvage value)"
}
```

---

## 2. Standard Subsystems & Architectural Criticality
| Subsystem | Baseline Criticality Weight | Role in Electronic Patient |
|:---|:---:|:---|
| **Processing** | 4.0 | Brain / MCU. If destroyed, high diagnostic penalty. |
| **Power** | 3.5 | LDO / Regulators / Filtering. If failed, risks downstream silicon overvoltage. |
| **Communication** | 2.5 | USB-UART bridge, RF transceiver. If failed, lost telemetry/firmware flash. |
| **Input/Output** | 1.5 | Headers, expansion pins. Repairable or bypassed easily. |
| **Protection** | 2.0 | Diodes, fuses. Sacrificial elements protecting processing silicon. |

---

## 3. Data Integrity & Verification Standard
- **Detection vs Electrical Confirmation:** An optical detector identifies **visual package type and bounding boundaries** with a confidence score. It must NEVER claim electrical functionality without physical test verification.
- **Datasheet Cross-Referencing:** Operational voltage limits ($V_{\text{min}}, V_{\text{max}}$), maximum current draw, and safe hot-air rework temperatures ($340^\circ\text{C}-360^\circ\text{C}$ for SMD, max 10 seconds dwell time) are strictly grounded in JEDEC standard J-STD-020 solder profiles.
