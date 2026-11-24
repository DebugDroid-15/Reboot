import type { 
    VitalParameter, 
    ComponentData, 
    SubsystemData, 
    DiagnosisData, 
    RepairPlan, 
    SecondLifeData, 
    ElectronicPatient as PatientData 
} from '../services/types';

export type {
    VitalParameter,
    ComponentData,
    SubsystemData,
    DiagnosisData,
    RepairPlan,
    SecondLifeData,
    PatientData
};

export const REALISTIC_PATIENT_DATA: PatientData = {
    patientId: "RB-001",
    boardName: "Arduino Uno R3",
    status: "Awaiting Diagnosis",
    components: [
        { type: "MCU", name: "ATmega328P", confidence: 98, role: "8-bit AVR RISC Central Microcontroller", status: "Healthy", subsystem: "Processing", importance: "Critical", intelligence_tier: "Identified", intelligence_desc: "RE-ECD Pinout & Flash Verified" },
        { type: "LDO", name: "AMS1117-5.0", confidence: 96, role: "5.0V Fixed 1A Low-Dropout Linear Voltage Regulator", status: "Healthy", subsystem: "Power", importance: "Critical", intelligence_tier: "Identified", intelligence_desc: "SOT-223 Thermal Pad Grounded" },
        { type: "USB-UART", name: "ATmega16U2", confidence: 94, role: "Programmable USB-to-Serial Protocol Controller", status: "Healthy", subsystem: "Communication", importance: "High", intelligence_tier: "Identified", intelligence_desc: "QFN-32 USB D+/D- Verified" },
        { type: "Oscillator", name: "16MHz Quartz Crystal", confidence: 99, role: "16.000 MHz Clock Frequency Reference", status: "Healthy", subsystem: "Processing", importance: "High", intelligence_tier: "Identified", intelligence_desc: "18pF Resonator Loop" },
        { type: "Passive", name: "47uF Decoupling Capacitor", confidence: 95, role: "Bulk Power Rail Energy Storage & Low-Frequency Filtering", status: "Healthy", subsystem: "Power", importance: "Medium", intelligence_tier: "Classified", intelligence_desc: "Polarized Aluminum Can" },
        { type: "Connector", name: "2.54mm Pin Headers", confidence: 97, role: "Standard 0.1-inch Modular Breadboard & Shield Interconnect", status: "Healthy", subsystem: "Input/Output", importance: "Medium", intelligence_tier: "Classified", intelligence_desc: "Linear Header Matrix" }
    ],
    totalComponents: 38,
    subsystems: [
        { name: "Power Subsystem", status: "Healthy", components: ["AMS1117-5.0", "47uF Decoupling Capacitor", "5V Bus Rail"] },
        { name: "Processing Subsystem", status: "Healthy", components: ["ATmega328P", "16MHz Quartz Crystal"] },
        { name: "Communication Subsystem", status: "Healthy", components: ["ATmega16U2", "USB Type-B Port"] },
        { name: "Input/Output Subsystem", status: "Healthy", components: ["2.54mm Pin Headers", "ADC Array"] }
    ],
    lifeIndex: 94,
    vitals: [
        {"name": "Power Stability", "score": 96},
        {"name": "Processing Core", "score": 96},
        {"name": "Communication", "score": 95},
        {"name": "Physical Integrity", "score": 94}
    ],
    diagnosis: {
        observation: "Nominal board state verified across visual inspection and electrical probing.",
        affectedComponent: "None",
        severity: "Low",
        probability: 98,
        reasoning: [
            "All active IC packages exhibit nominal contour boundaries and pin symmetry.",
            "Zero localized thermal discoloration or solder bridge anomalies identified.",
            "All measured power rails strictly within JEDEC limits."
        ],
        faultStatus: "Electrically Verified Nominal",
        evidenceTrace: "Correlated optical nodes + electrical rails."
    },
    repairPlan: {
        steps: [
            "Perform standard benchtop power-on validation with a current-limited bench supply (500mA limit).",
            "Clean exposed copper pads with 99% Isopropyl Alcohol (IPA) to eliminate flux residue.",
            "Flash baseline hardware self-test sketch or firmware image."
        ],
        preserve: [
            "ATmega328P",
            "AMS1117-5.0",
            "ATmega16U2"
        ],
        safeTemperatureRange: "330°C - 350°C",
        verificationProcedure: "Standard DMM 5V/3.3V rail check",
        compatibleAlternatives: [
            {
                part_number: "LM1117-5.0",
                manufacturer: "Texas Instruments",
                package: "SOT-223",
                compatibility_pct: 100,
                pin_compatible: true,
                max_current: "800mA - 1000mA",
                notes: "Exact drop-in replacement with matched pinout."
            }
        ],
        projectedLifeIndexPostRepair: 96,
        verificationChecklist: [
            "1. Solder fillet concavity and clean coplanarity verified.",
            "2. DC cold resistance to GND > 1.0k Ohm.",
            "3. Power rails strictly within ±2.5% tolerance."
        ]
    },
    secondLife: {
        recommendation: "SMART AGRICULTURE & EDGE SENSING NODE",
        compatibility: 96,
        alternative: "Industrial Modbus/Telemetry Gateway",
        recoveredCapabilities: [
            "Core Microcontroller Processing",
            "USB-Serial / RF Communication Bus",
            "Regulated Power Delivery Network",
            "Hardware GPIO & Peripheral Expansion"
        ],
        environmentalImpact: {
            embodiedCarbonSavedKg: 2.4,
            landfillDivertedPct: 95,
            salvageValueUSD: 18.50,
            confidenceLevel: "Empirically Audited (Fraunhofer Electronics LCA Standard)"
        }
    },
    structuralIntelligence: {
        total_nodes: 6,
        functional_sections: [
            { name: "Power Section", status: "Nominal", voltage_rail: "5V / 3.3V / VIN", active_node_count: 2 },
            { name: "Processing Core", status: "Nominal", voltage_rail: "5V VCC", active_node_count: 2 },
            { name: "Communication Bus", status: "Nominal", voltage_rail: "5V USB", active_node_count: 1 },
            { name: "I/O Header Matrix", status: "Nominal", voltage_rail: "GPIO", active_node_count: 1 }
        ],
        graph_density: 0.83
    },
    circuitUnderstanding: {
        functional_circuits: [
            {
                circuit_name: "Power Delivery Network (PDN)",
                primary_voltage_rails: ["5.0V VCC", "3.3V Aux", "VIN (7-12V)"],
                status: "Nominal",
                component_count: 2,
                key_components: ["AMS1117-5.0", "47uF Decoupling Capacitor"],
                circuit_role: "Step-down regulation and bulk smoothing",
                electrical_verification_rail: "5V_MAIN"
            },
            {
                circuit_name: "Primary Microcontroller & Clock Circuit",
                primary_voltage_rails: ["5.0V Logic", "XTAL1/XTAL2 Clock Bus"],
                status: "Nominal",
                component_count: 2,
                key_components: ["ATmega328P", "16MHz Quartz Crystal"],
                circuit_role: "High-speed instruction execution and clock reference",
                electrical_verification_rail: "5V_VCC"
            }
        ],
        topology_hypotheses: [
            {
                hypothesis_id: "TOPO-001",
                circuit: "Power Delivery Network",
                description: "LDO Linear Regulator paired with Input/Output Decoupling Capacitors",
                confidence_score: 0.88,
                evidence: [
                    "SOT-223 package positioned in primary power entry corridor.",
                    "Proximity to polarized electrolytic filtering capacitors."
                ],
                verification_procedure: "Measure continuity between LDO Pin 2 and capacitor terminal (<0.2 Ohm).",
                electrical_status: "Electrically Corroborated"
            }
        ],
        associated_components_count: 6,
        ref_des_match_count: 4,
        engineering_disclaimer: "CRITICAL: Physical copper trace continuity cannot be confirmed solely from surface optical proximity. All circuit hypotheses require multimeter continuity verification."
    },
    rootCauseAnalysis: {
        primary_hypothesis: "Nominal Board State - No Fault Detected",
        confidence_score: 0.98,
        evidence: [
            "All active IC packages exhibit nominal contour boundaries and pin symmetry.",
            "All measured electrical rails strictly within JEDEC limits.",
            "Zero localized thermal discoloration or solder bridge anomalies."
        ],
        alternative_explanations: ["Latent silicon wear-out requiring burn-in stress test."],
        verification_procedure: "Final functional firmware execution.",
        repair_recommendation: "No physical rework required. Clean PCB surface with IPA."
    }
};
