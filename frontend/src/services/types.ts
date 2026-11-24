export interface ComponentData {
  type: string;
  name: string;
  confidence: number;
  role: string;
  status: 'Healthy' | 'Warning' | 'Critical';
  position?: number[];
  subsystem?: string;
  importance?: string;
}

export interface SubsystemData {
  name: string;
  status: 'Healthy' | 'Warning' | 'Critical';
  components: string[];
}

export interface VitalParameter {
  name: string;
  score: number;
}

export interface DiagnosisData {
  observation: string;
  affectedComponent: string;
  severity: string;
  probability: number;
  reasoning: string[];
  faultStatus?: string;
  evidenceTrace?: string;
}

export interface RepairPlan {
  steps: string[];
  preserve: string[];
  safeTemperatureRange?: string;
  verificationProcedure?: string;
}

export interface EnvironmentalImpactData {
  embodiedCarbonSavedKg?: number;
  landfillDivertedPct?: number;
  salvageValueUSD?: number;
  confidenceLevel?: string;
}

export interface SecondLifeData {
  recommendation: string;
  compatibility: number;
  alternative: string;
  recoveredCapabilities: string[];
  environmentalImpact?: EnvironmentalImpactData;
}

export interface ElectronicPatient {
  patientId: string;
  boardName: string;
  status: string;
  components: ComponentData[];
  totalComponents: number;
  subsystems: SubsystemData[];
  lifeIndex: number;
  vitals: VitalParameter[];
  diagnosis: DiagnosisData;
  repairPlan: RepairPlan;
  secondLife: SecondLifeData;
  processed_image_base64?: string;
}

export interface SecondLifeRecommendation {
  recommendation: string;
  compatibility: number;
  alternative: string;
  recoveredCapabilities: string[];
}
