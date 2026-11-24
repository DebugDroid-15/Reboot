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
