from pydantic import BaseModel
from typing import List, Optional

class ComponentData(BaseModel):
    type: str
    name: str
    confidence: int
    role: str
    status: str
    position: Optional[List[int]] = None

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

class RepairPlan(BaseModel):
    steps: List[str]
    preserve: List[str]

class SecondLifeData(BaseModel):
    recommendation: str
    compatibility: int
    alternative: str
    recoveredCapabilities: List[str]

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
