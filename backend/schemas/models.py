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
