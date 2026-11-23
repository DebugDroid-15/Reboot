export const DEMO_PATIENT_DATA = {
    patientId: "RB-001",
    boardName: "Arduino Mega Controller Board",
    status: "Awaiting Diagnosis",
    components: [
        { type: "MCU", name: "ATmega2560", confidence: 99, status: "healthy" },
        { type: "Power IC", name: "AMS1117-5.0", confidence: 94, status: "failed" },
        { type: "Capacitor", name: "47uF", confidence: 88, status: "failed" },
        { type: "Connector", name: "USB-B", confidence: 91, status: "healthy" },
    ],
    totalComponents: 38,
    subsystems: {
        Processing: "Healthy",
        Power: "Warning",
        Interface: "Healthy"
    },
    lifeIndex: 78,
    diagnosis: "Power regulation degradation suspected. Voltage regulation stage shows signs of thermal stress.",
    repairPlan: [
        "Replace damaged capacitor network",
        "Inspect voltage regulator",
        "Validate power rails",
        "Perform functional testing"
    ],
    secondLife: {
        recommendation: "SMART AGRICULTURE NODE",
        compatibility: 91,
        alternative: "Environmental Monitoring System"
    }
};
