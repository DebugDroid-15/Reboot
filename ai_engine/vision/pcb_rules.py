# Task 5: PCB Knowledge Layer

KNOWLEDGE_BASE = {
    "arduino_uno": {
        "MCU": {
            "region": "center area",
            "expected_components": ["ATmega328P"]
        },
        "USB Interface": {
            "region": "left side",
            "expected_components": ["CH340", "ATmega16U2", "USB Connector"]
        },
        "Power Regulation": {
            "region": "near power input (bottom left)",
            "expected_components": ["AMS1117", "Barrel Jack", "Capacitor Network"]
        },
        "Timing": {
            "region": "near MCU",
            "expected_components": ["16MHz Crystal"]
        }
    },
    "arduino_mega": {
        "MCU": {
            "region": "center area",
            "expected_components": ["ATmega2560"]
        }
    }
}

def validate_by_rules(board_type: str, comp_type: str, x_pct: float, y_pct: float) -> dict:
    """
    Use this only as validation, not hardcoded detection.
    Provides functional role and expected names based on region.
    """
    board_rules = KNOWLEDGE_BASE.get(board_type, KNOWLEDGE_BASE["arduino_uno"])
    
    # Very rudimentary positional heuristics for validation
    if x_pct < 0.3 and y_pct < 0.7:
        return {"role": "Communication", "name_guess": "USB Interface"}
    elif x_pct > 0.4 and x_pct < 0.8 and y_pct > 0.3 and y_pct < 0.8:
        return {"role": "Processing Core", "name_guess": "MCU"}
    elif y_pct > 0.7 and x_pct < 0.5:
        return {"role": "Power Regulation", "name_guess": "Voltage Regulator"}
    else:
        return {"role": "Passive/IO", "name_guess": "Component"}
