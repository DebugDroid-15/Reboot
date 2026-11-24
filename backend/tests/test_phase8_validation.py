"""
RE:BOOT Phase 8 Comprehensive Engineering Validation Suite
Automated Unit, Safety, Negative, and Protocol Tests
"""

import sys
import os
import json
import time
import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from ai_engine.digital_twin.component_database import ComponentDataset
from ai_engine.diagnosis.fault_localization_engine import (
    FaultLocalizationEngine, STATUS_NOMINAL, STATUS_FAULT_ISOLATED,
    STATUS_INSUFFICIENT_EVIDENCE, STATUS_AMBIGUOUS_SYMPTOMS
)
from ai_engine.recommendation.repair_engine import IntelligentRepairAssistant
from ai_engine.health_engine.resurrection_assessor import (
    ResurrectionAssessor, STATUS_SIMULATED, STATUS_FAILED_SAFETY,
    STATUS_NOT_TESTED, STATUS_PHYSICALLY_VERIFIED, STATUS_FUNCTIONALLY_VERIFIED
)
from hardware.serial_telemetry_bridge import (
    SerialTelemetryBridge, PROVENANCE_PHYSICAL, PROVENANCE_SIMULATED, PROVENANCE_MANUAL
)

def test_serial_protocol_framing_valid():
    bridge = SerialTelemetryBridge()
    now = time.time()
    valid_packet = json.dumps({
        "type": "HIL_TELEMETRY",
        "timestamp": now,
        "rails": [
            {"net_name": "5V_MAIN", "measured_value": 5.01, "unit": "V"}
        ]
    })
    is_valid, parsed, msg = bridge.validate_packet_framing(valid_packet)
    assert is_valid is True
    assert parsed is not None
    assert parsed["rails"][0]["measured_value"] == 5.01

def test_serial_protocol_framing_corrupt_rejection():
    bridge = SerialTelemetryBridge()
    # Missing closing brace
    corrupt_packet = '{"type": "HIL_TELEMETRY", "rails": [{"net_name": "5V_MAIN", "measured_value": 5.01}'
    is_valid, parsed, msg = bridge.validate_packet_framing(corrupt_packet)
    assert is_valid is False
    assert parsed is None

    # Missing mandatory rails key
    incomplete_packet = json.dumps({"type": "HIL_TELEMETRY", "timestamp": time.time()})
    is_valid2, parsed2, msg2 = bridge.validate_packet_framing(incomplete_packet)
    assert is_valid2 is False
    assert "missing 'rails'" in msg2.lower()

def test_serial_protocol_stale_telemetry_rejection():
    bridge = SerialTelemetryBridge()
    stale_time = time.time() - 10.0  # 10 seconds old
    stale_packet = json.dumps({
        "type": "HIL_TELEMETRY",
        "timestamp": stale_time,
        "rails": [{"net_name": "5V_MAIN", "measured_value": 5.00}]
    })
    is_valid, parsed, msg = bridge.validate_packet_framing(stale_packet)
    assert is_valid is False
    assert "stale telemetry rejected" in msg.lower()

def test_electrical_safety_pre_power_isolation():
    assistant = IntelligentRepairAssistant()
    # Linear regulator with Critical severity
    strat = assistant.evaluate_repair_strategy("AMS1117-5.0", 45, "Critical")
    isolation_rule = strat.get("isolation_rule")
    assert isolation_rule is not None
    assert "SAFETY-CRITICAL ISOLATION RULE" in isolation_rule
    assert "<100 Ohms" in isolation_rule
    assert "DO NOT APPLY POWER" in isolation_rule

def test_negative_safety_rail_overvoltage_rejection():
    assessor = ResurrectionAssessor()
    # Severe overvoltage on 5V rail: 6.45V (limits 4.75V - 5.25V)
    unsafe_measurements = [
        {"net_name": "5V_MAIN", "measured_value": 6.45, "unit": "V"}
    ]
    res = assessor.assess_resurrection(
        board_type="arduino_uno",
        patient_id="TEST-FAIL-01",
        repaired_component="AMS1117-5.0",
        pre_repair_life_index=45,
        post_measurements=unsafe_measurements,
        instrumentation_source="SIMULATED_MEASUREMENT"
    )
    cert = res["resurrection_certificate"]
    assert cert["resurrection_status"] == STATUS_FAILED_SAFETY
    assert cert["safe_for_second_life"] is False
    assert res["is_certified"] is False
    assert len(cert["failure_reasons"]) > 0
    assert "exceeds max" in cert["failure_reasons"][0]

def test_resurrection_missing_measurements_not_tested():
    assessor = ResurrectionAssessor()
    res = assessor.assess_resurrection(
        board_type="arduino_uno",
        patient_id="TEST-EMPTY-01",
        repaired_component="AMS1117-5.0",
        pre_repair_life_index=45,
        post_measurements=[]
    )
    cert = res["resurrection_certificate"]
    assert cert["resurrection_status"] == STATUS_NOT_TESTED
    assert res["is_certified"] is False

def test_resurrection_simulated_never_physically_verified():
    assessor = ResurrectionAssessor()
    # Perfect nominal rails but source is SIMULATED
    nominal_measurements = [
        {"net_name": "5V_MAIN", "measured_value": 5.01, "unit": "V"},
        {"net_name": "3V3_AUX", "measured_value": 3.30, "unit": "V"}
    ]
    res = assessor.assess_resurrection(
        board_type="arduino_uno",
        patient_id="TEST-SIM-01",
        repaired_component="AMS1117-5.0",
        pre_repair_life_index=45,
        post_measurements=nominal_measurements,
        instrumentation_source=PROVENANCE_SIMULATED
    )
    cert = res["resurrection_certificate"]
    assert cert["resurrection_status"] == STATUS_SIMULATED
    assert cert["is_physically_verified"] is False
    assert cert["estimated_environmental_impact"]["is_estimate"] is True

def test_fault_localization_nominal_board():
    locator = FaultLocalizationEngine()
    components = [
        {"name": "ATmega328P", "status": "Nominal", "confidence": 98, "importance": "Critical"},
        {"name": "AMS1117-5.0", "status": "Nominal", "confidence": 95, "importance": "Critical"}
    ]
    rails = [
        {"net_name": "5V_MAIN", "measured_value": 5.02, "status": "Pass"}
    ]
    res = locator.localize_faults(components=components, electrical_rails=rails)
    assert res["diagnostic_status"] == STATUS_NOMINAL
    assert res["primary_suspect"] == "None"
    assert res["diagnostic_certainty"] >= 0.90

def test_fault_localization_ambiguous_symptoms():
    locator = FaultLocalizationEngine()
    components = [
        {"name": "ATmega328P", "status": "Nominal", "confidence": 90},
        {"name": "AMS1117-5.0", "status": "Nominal", "confidence": 90}
    ]
    # Two simultaneous faulty rails without visual damage clue
    rails = [
        {"net_name": "5V_MAIN", "measured_value": 3.20, "status": "Low"},
        {"net_name": "3V3_AUX", "measured_value": 1.80, "status": "Low"}
    ]
    res = locator.localize_faults(components=components, electrical_rails=rails)
    assert res["diagnostic_status"] == STATUS_AMBIGUOUS_SYMPTOMS
    assert res["primary_suspect"] == "UNDETERMINED"
    assert "POWER_DISTRIBUTION_NETWORK" in res["next_most_informative_measurement"]["target_net"]

def test_regulator_compatibility_grounded_classifications():
    assistant = IntelligentRepairAssistant()
    strat = assistant.evaluate_repair_strategy("AMS1117-5.0", 45, "Critical")
    alts = strat["compatible_alternatives"]
    
    # Verify LM1117-5.0 has CONDITIONAL_ALTERNATIVE with stability warning
    lm1117 = next(a for a in alts if "LM1117-5.0" in a["part_number"])
    assert lm1117["compatibility_classification"] == "CONDITIONAL_ALTERNATIVE"
    assert "ESR" in lm1117["notes"]

    strat33 = assistant.evaluate_repair_strategy("AMS1117-3.3", 45, "Critical")
    alts33 = strat33["compatible_alternatives"]
    # Verify TLV1117 is DROP_IN_VERIFIED with ceramic compatibility
    tlv = next(a for a in alts33 if "TLV1117-33IDCYR" in a["part_number"])
    assert tlv["compatibility_classification"] == "DROP_IN_VERIFIED"

def test_dataset_provenance_and_schema():
    dataset_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../data/reboot_component_dataset.json"))
    with open(dataset_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    comps = data.get("components", [])
    assert len(comps) == 30, "Must contain exactly 30 component records"
    
    seen_ids = set()
    for c in comps:
        cid = c["component_id"]
        assert cid not in seen_ids, f"Duplicate component_id: {cid}"
        seen_ids.add(cid)
        
        # Verify provenance exists and has required fields
        prov = c.get("provenance")
        assert prov is not None, f"Missing provenance for {cid}"
        assert "document_reference" in prov, f"Missing document_reference for {cid}"
        assert "verification_level" in prov, f"Missing verification_level for {cid}"
        assert prov["verification_level"] in ("VERIFIED", "PARTIALLY_VERIFIED", "UNVERIFIED")

if __name__ == "__main__":
    print("Running standalone validation test suite...")
    test_serial_protocol_framing_valid()
    print("✓ test_serial_protocol_framing_valid passed")
    test_serial_protocol_framing_corrupt_rejection()
    print("✓ test_serial_protocol_framing_corrupt_rejection passed")
    test_serial_protocol_stale_telemetry_rejection()
    print("✓ test_serial_protocol_stale_telemetry_rejection passed")
    test_electrical_safety_pre_power_isolation()
    print("✓ test_electrical_safety_pre_power_isolation passed")
    test_negative_safety_rail_overvoltage_rejection()
    print("✓ test_negative_safety_rail_overvoltage_rejection passed")
    test_resurrection_missing_measurements_not_tested()
    print("✓ test_resurrection_missing_measurements_not_tested passed")
    test_resurrection_simulated_never_physically_verified()
    print("✓ test_resurrection_simulated_never_physically_verified passed")
    test_fault_localization_nominal_board()
    print("✓ test_fault_localization_nominal_board passed")
    test_fault_localization_ambiguous_symptoms()
    print("✓ test_fault_localization_ambiguous_symptoms passed")
    test_regulator_compatibility_grounded_classifications()
    print("✓ test_regulator_compatibility_grounded_classifications passed")
    test_dataset_provenance_and_schema()
    print("✓ test_dataset_provenance_and_schema passed")
    print("\nALL 11 PHASE 8 VALIDATION TESTS PASSED 100%!")
