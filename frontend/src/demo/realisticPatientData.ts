export interface VitalParameter {
    name: string;
    score: number;
}

export interface ComponentData {
    type: string;
    name: string;
    confidence: number;
    role: string;
    status: 'Healthy' | 'Warning' | 'Critical';
    subsystem?: string;
    importance?: string;
}

export interface SubsystemData {
    name: string;
    status: 'Healthy' | 'Warning' | 'Critical';
    components: string[];
}

export interface DiagnosisData {
    observation: string;
    affectedComponent: string;
    severity: string;
    probability: number;
    reasoning: string[];
}

export interface RepairPlan {
    steps: string[];
    preserve: string[];
}

export interface SecondLifeData {
    recommendation: string;
    compatibility: number;
    alternative: string;
    recoveredCapabilities: string[];
}

export interface PatientData {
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
    processedImageBase64?: string;
}

export const REALISTIC_PATIENT_DATA: PatientData = {
    patientId: "RB-001",
    boardName: "Arduino Mega Controller Board",
    status: "Awaiting Diagnosis",
    components: [
        { type: "MCU", name: "ATmega2560", confidence: 98, role: "Processing Unit", status: "Healthy" },
        { type: "LDO", name: "AMS1117", confidence: 94, role: "Power Regulation", status: "Warning" },
        { type: "Interface", name: "USB-UART", confidence: 91, role: "Communication", status: "Healthy" },
        { type: "Passive", name: "Capacitor Network", confidence: 88, role: "Power Filtering", status: "Critical" },
        { type: "Oscillator", name: "16MHz Crystal", confidence: 99, role: "Timing", status: "Healthy" },
        { type: "Connector", name: "Header Pins", confidence: 95, role: "I/O", status: "Healthy" }
    ],
    totalComponents: 38,
    subsystems: [
        { name: "Power Subsystem", status: "Warning", components: ["AMS1117", "Capacitor Network", "Protection diode"] },
        { name: "Processing Subsystem", status: "Healthy", components: ["ATmega2560", "16MHz Crystal"] },
        { name: "Communication Subsystem", status: "Healthy", components: ["USB-UART", "TX/RX Headers"] },
        { name: "Input/Output Subsystem", status: "Healthy", components: ["Header Pins", "ADC Array"] }
    ],
    lifeIndex: 78,
    vitals: [
        { name: "Power Stability", score: 72 },
        { name: "Processing Core", score: 96 },
        { name: "Communication", score: 90 },
        { name: "Physical Integrity", score: 75 }
    ],
    diagnosis: {
        observation: "Power subsystem degradation detected.",
        affectedComponent: "AMS1117 Voltage Regulator & Capacitor Network",
        severity: "Medium",
        probability: 86,
        reasoning: [
            "Power filtering imbalance detected on 5V rail.",
            "Component thermal stress signatures on regulator.",
            "Capacitor ESR degradation possibility."
        ]
    },
    repairPlan: {
        steps: [
            "Replace damaged power regulator (AMS1117).",
            "Inspect and replace 47uF capacitor network.",
            "Verify voltage rails (3.3V and 5V) under load.",
            "Perform functional validation of processing core."
        ],
        preserve: [
            "MCU (ATmega2560)",
            "PCB substrate and traces",
            "Communication circuit"
        ]
    },
    secondLife: {
        recommendation: "SMART AGRICULTURE NODE",
        compatibility: 91,
        alternative: "Environmental Monitoring Device",
        recoveredCapabilities: ["Processing", "GPIO Expansion", "Communication"]
    }
};
