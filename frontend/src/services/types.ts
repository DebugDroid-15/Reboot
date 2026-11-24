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
  difficultyRating?: string;
  estimatedReworkTimeMinutes?: number;
  equipmentRequired?: string[];
  isolationRule?: string;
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

export interface FunctionalCircuitData {
  circuit_name: string;
  primary_voltage_rails: string[];
  status: string;
  component_count: number;
  key_components: string[];
  circuit_role: string;
  electrical_verification_rail?: string;
}

export interface TopologyHypothesisData {
  hypothesis_id: string;
  circuit: string;
  description: string;
  confidence_score: number;
  evidence: string[];
  verification_procedure: string;
  electrical_status: string;
}

export interface CircuitUnderstandingData {
  functional_circuits: FunctionalCircuitData[];
  topology_hypotheses: TopologyHypothesisData[];
  associated_components_count: number;
  ref_des_match_count: number;
  engineering_disclaimer: string;
}

export interface RootCauseAnalysisData {
  primary_hypothesis: string;
  confidence_score: number;
  evidence: string[];
  alternative_explanations: string[];
  verification_procedure: string;
  repair_recommendation: string;
}

export interface DatasheetInfo {
  part_number: string;
  manufacturer: string;
  category: string;
  functional_description: string;
  package: {
    standard_name?: string;
    mounting_type?: string;
    pin_count?: number;
  };
  pin_configuration: string[];
  electrical_characteristics: Record<string, any>;
  absolute_maximum_ratings: Record<string, any>;
  failure_modes: Array<{
    code: string;
    description: string;
    electrical_verification: string;
    severity: string;
  }>;
  rework_parameters: {
    safe_temperature_range_c?: number[];
    recommended_nozzle_mm?: number;
    flux_type?: string;
  };
  salvage_value_usd?: number;
  provenance: {
    source: string;
    license?: string;
  };
  is_verified_datasheet: boolean;
}

export interface CascadingRisk {
  failure_event: string;
  risk_level: string;
  propagation_path: string[];
  affected_subsystems: string[];
  prevention_isolation_rule: string;
}

export interface NextInformativeMeasurement {
  target_net: string;
  probe_test_points: string[];
  instrument_mode: string;
  expected_nominal: string;
  diagnostic_threshold: string;
  rationale: string;
  priority: string;
}

export interface ResurrectionCertificate {
  certificate_id: string;
  patient_id: string;
  board_type: string;
  repaired_component: string;
  pre_repair_life_index: number;
  post_repair_life_index: number;
  life_index_delta: number;
  timestamp: string;
  instrumentation_source: string;
  calibrated_zero_error: boolean;
  verified_rails: Array<{
    net_name: string;
    measured_value: number;
    nominal_value: number;
    tolerance_pct: number;
    status: string;
    delta_from_nominal_v: number;
  }>;
  resurrection_status: string;
  safe_for_second_life: boolean;
  failure_reasons?: string[];
  recommended_second_life_role: string;
  diverted_e_waste_grams: number;
  embodied_carbon_saved_kg: number;
  salvage_value_preserved_usd: number;
  resurrection_officer: string;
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
  circuitUnderstanding?: CircuitUnderstandingData;
  rootCauseAnalysis?: RootCauseAnalysisData;
  datasheets?: Record<string, DatasheetInfo>;
  cascadingRisks?: CascadingRisk[];
  nextInformativeMeasurement?: NextInformativeMeasurement;
  resurrectionCertificate?: ResurrectionCertificate;
}

export interface SecondLifeRecommendation {
  recommendation: string;
  compatibility: number;
  alternative: string;
  recoveredCapabilities: string[];
}
