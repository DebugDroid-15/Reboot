from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class ComponentData(BaseModel):
    type: str
    name: str
    confidence: int
    role: str
    status: str
    position: Optional[List[int]] = None
    subsystem: Optional[str] = None
    importance: Optional[str] = None
    intelligence_tier: Optional[str] = "Identified"
    intelligence_desc: Optional[str] = None
    package_type: Optional[str] = None
    evidence_source: Optional[str] = None
    reference_designator: Optional[str] = None
    pin_count_estimate: Optional[int] = None
    is_profile_independent: Optional[bool] = None

class SubsystemData(BaseModel):
    name: str
    status: str
    components: List[str]

class VitalParameter(BaseModel):
    name: str
    score: int

class DiagnosisData(BaseModel):
    observation: str
    affectedComponent: str
    severity: str
    probability: int
    reasoning: List[str]
    faultStatus: Optional[str] = "Suspected"
    evidenceTrace: Optional[str] = None

class CompatibleAlternative(BaseModel):
    part_number: str
    manufacturer: str
    package: str
    compatibility_pct: int
    pin_compatible: bool
    max_current: Optional[str] = None
    notes: str

class RepairPlan(BaseModel):
    steps: List[str]
    preserve: List[str]
    safeTemperatureRange: Optional[str] = None
    verificationProcedure: Optional[str] = None
    compatibleAlternatives: Optional[List[CompatibleAlternative]] = None
    projectedLifeIndexPostRepair: Optional[int] = None
    verificationChecklist: Optional[List[str]] = None
    difficultyRating: Optional[str] = "Intermediate (Standard Hot-Air SMD Rework)"
    estimatedReworkTimeMinutes: Optional[int] = 15
    equipmentRequired: Optional[List[str]] = None
    isolationRule: Optional[str] = None

class EnvironmentalImpactData(BaseModel):
    embodiedCarbonSavedKg: Optional[float] = 2.4
    landfillDivertedPct: Optional[int] = 95
    salvageValueUSD: Optional[float] = 18.50
    confidenceLevel: Optional[str] = "Empirically Audited"

class SecondLifeData(BaseModel):
    recommendation: str
    compatibility: int
    alternative: str
    recoveredCapabilities: List[str]
    environmentalImpact: Optional[EnvironmentalImpactData] = None

class ElectricalRailData(BaseModel):
    net_name: str
    nominal_value: float
    measured_value: float
    unit: str
    tolerance_pct: float
    source: str
    status: str
    notes: Optional[str] = None

class BusTelemetryData(BaseModel):
    bus_type: str
    status: str
    detected_devices: List[str]
    pullup_health: str
    notes: Optional[str] = None

class HILTelemetryData(BaseModel):
    session_id: str
    instrumentation_source: str
    overall_electrical_health: str
    confidence_score: int
    rails: List[ElectricalRailData]
    buses: List[BusTelemetryData]
    is_post_repair_verified: Optional[bool] = False

class CircuitEdge(BaseModel):
    net_type: str
    relationship: str
    direction: str

class FunctionalSection(BaseModel):
    name: str
    status: str
    voltage_rail: str
    active_node_count: int

class StructuralIntelligenceData(BaseModel):
    total_nodes: int
    functional_sections: List[FunctionalSection]
    graph_density: float

class FunctionalCircuitData(BaseModel):
    circuit_name: str
    primary_voltage_rails: List[str]
    status: str
    component_count: int
    key_components: List[str]
    circuit_role: str
    electrical_verification_rail: Optional[str] = None

class TopologyHypothesisData(BaseModel):
    hypothesis_id: str
    circuit: str
    description: str
    confidence_score: float
    evidence: List[str]
    verification_procedure: str
    electrical_status: str

class CircuitUnderstandingData(BaseModel):
    functional_circuits: List[FunctionalCircuitData]
    topology_hypotheses: List[TopologyHypothesisData]
    associated_components_count: int
    ref_des_match_count: int
    engineering_disclaimer: str

class RootCauseAnalysisData(BaseModel):
    primary_hypothesis: str
    confidence_score: float
    evidence: List[str]
    alternative_explanations: List[str]
    verification_procedure: str
    repair_recommendation: str

class DatasheetInfo(BaseModel):
    part_number: str
    manufacturer: str
    category: str
    functional_description: str
    package: Dict[str, Any]
    pin_configuration: List[str]
    electrical_characteristics: Dict[str, Any]
    absolute_maximum_ratings: Dict[str, Any]
    failure_modes: List[Dict[str, Any]]
    rework_parameters: Dict[str, Any]
    salvage_value_usd: Optional[float] = 0.50
    provenance: Dict[str, Any]
    is_verified_datasheet: bool

class CascadingRisk(BaseModel):
    failure_event: str
    risk_level: str
    propagation_path: List[str]
    affected_subsystems: List[str]
    prevention_isolation_rule: str

class NextInformativeMeasurement(BaseModel):
    target_net: str
    probe_test_points: List[str]
    instrument_mode: str
    expected_nominal: str
    diagnostic_threshold: str
    rationale: str
    priority: str

class ResurrectionCertificate(BaseModel):
    certificate_id: str
    patient_id: str
    board_type: str
    repaired_component: str
    pre_repair_life_index: int
    post_repair_life_index: int
    life_index_delta: int
    timestamp: str
    instrumentation_source: str
    calibrated_zero_error: bool
    verified_rails: List[Dict[str, Any]]
    resurrection_status: str
    safe_for_second_life: bool
    failure_reasons: Optional[List[str]] = None
    recommended_second_life_role: str
    diverted_e_waste_grams: float
    embodied_carbon_saved_kg: float
    salvage_value_preserved_usd: float
    resurrection_officer: str

class ElectronicPatient(BaseModel):
    patientId: str
    boardName: str
    status: str
    components: List[ComponentData]
    totalComponents: int
    subsystems: List[SubsystemData]
    lifeIndex: int
    vitals: List[VitalParameter]
    diagnosis: DiagnosisData
    repairPlan: RepairPlan
    secondLife: SecondLifeData
    processed_image_base64: Optional[str] = None
    hilTelemetry: Optional[HILTelemetryData] = None
    structuralIntelligence: Optional[StructuralIntelligenceData] = None
    circuitUnderstanding: Optional[CircuitUnderstandingData] = None
    rootCauseAnalysis: Optional[RootCauseAnalysisData] = None
    datasheets: Optional[Dict[str, DatasheetInfo]] = None
    cascadingRisks: Optional[List[CascadingRisk]] = None
    nextInformativeMeasurement: Optional[NextInformativeMeasurement] = None
    resurrectionCertificate: Optional[ResurrectionCertificate] = None
