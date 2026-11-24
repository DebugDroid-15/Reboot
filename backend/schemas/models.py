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

class RepairPlan(BaseModel):
    steps: List[str]
    preserve: List[str]
    safeTemperatureRange: Optional[str] = None
    verificationProcedure: Optional[str] = None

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
