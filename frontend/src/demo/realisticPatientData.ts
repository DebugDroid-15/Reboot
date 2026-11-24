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
        { type: "MCU", name: "ATmega328P", confidence: 98, role: "8-bit AVR RISC Central Microcontroller", status: "Healthy", subsystem: "Processing", importance: "Critical" },
        { type: "LDO", name: "AMS1117-5.0", confidence: 96, role: "5.0V Fixed 1A Low-Dropout Linear Voltage Regulator", status: "Healthy", subsystem: "Power", importance: "Critical" },
        { type: "USB-UART", name: "ATmega16U2", confidence: 94, role: "Programmable USB-to-Serial Protocol Controller", status: "Healthy", subsystem: "Communication", importance: "High" },
        { type: "Oscillator", name: "16MHz Quartz Crystal", confidence: 99, role: "16.000 MHz Clock Frequency Reference", status: "Healthy", subsystem: "Processing", importance: "High" },
        { type: "Passive", name: "47uF Decoupling Capacitor", confidence: 95, role: "Bulk Power Rail Energy Storage & Low-Frequency Filtering", status: "Healthy", subsystem: "Power", importance: "Medium" },
        { type: "Connector", name: "2.54mm Pin Headers", confidence: 97, role: "Standard 0.1-inch Modular Breadboard & Shield Interconnect", status: "Healthy", subsystem: "Input/Output", importance: "Medium" }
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
        observation: "Nominal board state across all detected silicon packages and passives.",
        affectedComponent: "None",
        severity: "Low",
        probability: 98,
        reasoning: [
            "All active IC packages exhibit nominal contour boundaries and pin symmetry.",
            "Zero localized thermal discoloration or solder bridge anomalies identified.",
            "Power decoupling capacitors show no volumetric bulging or rupture signatures."
        ],
        faultStatus: "Verified Nominal",
        evidenceTrace: "Optical inspection confirms integrity across all recognized components."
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
        verificationProcedure: "Standard DMM 5V/3.3V rail check"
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
    }
};
