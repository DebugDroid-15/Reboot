export interface ComponentData {
  type: string;
  name: string;
  confidence: number;
  role: string;
  status: 'Healthy' | 'Warning' | 'Critical';
  position?: number[];
  subsystem?: string;
  importance?: string;
  intelligence_tier?: string;
  intelligence_desc?: string;
  package_type?: string;
  evidence_source?: string;
  reference_designator?: string;
  pin_count_estimate?: number;
  is_profile_independent?: boolean;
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

export interface CompatibleAlternative {
  part_number: string;
  manufacturer: string;
  package: string;
  compatibility_pct: number;
  pin_compatible: boolean;
  max_current?: string;
  notes: string;
}

export interface RepairPlan {
  steps: string[];
  preserve: string[];
  safeTemperatureRange?: string;
  verificationProcedure?: string;
  compatibleAlternatives?: CompatibleAlternative[];
  projectedLifeIndexPostRepair?: number;
  verificationChecklist?: string[];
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

export interface ElectricalRailData {
  net_name: string;
  nominal_value: number;
  measured_value: number;
  unit: string;
  tolerance_pct: number;
  source: string;
  status: 'Pass' | 'High' | 'Low' | 'OpenCircuit' | 'ShortToGnd' | string;
  notes?: string;
}

export interface BusTelemetryData {
  bus_type: string;
  status: string;
  detected_devices: string[];
  pullup_health: string;
  notes?: string;
}

export interface HILTelemetryData {
  session_id: string;
  instrumentation_source: string;
  overall_electrical_health: string;
  confidence_score: number;
  rails: ElectricalRailData[];
  buses: BusTelemetryData[];
  is_post_repair_verified?: boolean;
}

export interface FunctionalSection {
  name: string;
  status: string;
  voltage_rail: string;
  active_node_count: number;
}

export interface StructuralIntelligenceData {
  total_nodes: number;
  functional_sections: FunctionalSection[];
  graph_density: number;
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
  hilTelemetry?: HILTelemetryData;
  structuralIntelligence?: StructuralIntelligenceData;
}

export interface SecondLifeRecommendation {
  recommendation: string;
  compatibility: number;
  alternative: string;
  recoveredCapabilities: string[];
}
