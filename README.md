# RE:BOOT: Autonomous AI-Powered Electronics Diagnostic & Resurrection Platform

> *"Treat every circuit like a patient: diagnose it thoroughly before declaring it dead, isolate the failing block, verify on the bench, and repurpose surviving silicon."*

[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-blue)](https://github.com/DebugDroid-15/Reboot)
[![Frontend](https://img.shields.io/badge/Frontend-React%2018%20%7C%20TypeScript%20%7C%20Vite%20%7C%20Tailwind-cyan)](https://github.com/DebugDroid-15/Reboot)
[![Backend](https://img.shields.io/badge/Backend-FastAPI%20%7C%20Python%203.11-green)](https://github.com/DebugDroid-15/Reboot)
[![Vision](https://img.shields.io/badge/Vision-YOLOv8%20%2B%20RapidOCR%20(ONNX)-orange)](https://github.com/DebugDroid-15/Reboot)
[![Hardware](https://img.shields.io/badge/Hardware-HIL%20Telemetry%20Bridge%20%28USB--Serial%29-purple)](https://github.com/DebugDroid-15/Reboot)
[![License](https://img.shields.io/badge/License-MIT%20with%20Safety%20Waiver-red)](LICENSE)

---

## 1. System Overview

**RE:BOOT** is an autonomous engineering platform designed to inspect, triage, diagnose, and certify post-consumer printed circuit boards (PCBs). Rather than discarding faulty hardware into e-waste streams, RE:BOOT treats each board as an **Electronic Patient**, analyzing physical components through neural computer vision, cross-referencing datasheets, capturing live multimeter telemetry via Hardware-in-the-Loop (HIL), guiding surgical rework, and issuing verifiable Resurrection Certificates for certified second-life applications.

---

## 2. Visual Interface & Diagnostic Gallery

| 1. Mission-Control Landing & Telemetry | 2. Core Architecture & SDG Impact Matrix |
| :---: | :---: |
| ![Landing Hero](screenshots/01_landing_hero.png) | ![Landing Architecture](screenshots/02_landing_technology.png) |

| 3. Electronic Patient Admission & Presets | 4. Component Intelligence & OCR Markings |
| :---: | :---: |
| ![Patient Admission](screenshots/03_patient_admission.png) | ![Component Intelligence](screenshots/04_component_intelligence.png) |

| 5. Digital Twin & HIL Multimeter Telemetry | 6. Clinical Triage & Cascading Risk |
| :---: | :---: |
| ![Digital Twin & HIL](screenshots/05_digital_twin_and_hil.png) | ![Clinical Triage](screenshots/06_clinical_triage.png) |

| 7. Hardware Surgery & Bench Verification | 8. Circular Second-Life Valuation |
| :---: | :---: |
| ![Hardware Surgery](screenshots/07_hardware_surgery.png) | ![Second Life](screenshots/08_second_life_valuation.png) |

---

## 3. Key Architectural Pillars

### A. Optical Intelligence Layer
- **YOLOv8 Neural Detection**: High-speed component detection trained across 22 electronic classes (ICs, voltage regulators, capacitors, resistors, oscillators, connectors, diodes, and transistors).
- **RapidOCR PP-OCRv6 Neural Scene Text**: Native ONNX-runtime OCR extracting silkscreen reference designators (`R1`, `C3`, `U1`, `3V3`, `5V`, `GND`) and IC laser markings directly from PCB surface regions without requiring external system dependencies.
- **Strict Evidence Taxonomy**: Explicitly separates optical detections into four grounded tiers:
  1. *Detected* (raw bounding box from vision engine)
  2. *Classified* (package geometry matched)
  3. *Identified* (part number matched in component knowledge base)
  4. *Electrically Verified* (confirmed by bench probe measurements)

### B. Electronic Intelligence Layer
- **RE-ECD (RE:BOOT Electronics Component Dataset)**: Structured component database containing verified electrical characteristics, pin assignments, absolute maximum ratings, and failure modes.
- **Intelligent Datasheet Engine**: Dynamic retrieval of semiconductor parameters and thermal rework envelopes (JEDEC reflow constraints).
- **Circuit Understanding & Topology Engine**: Partitions detected nodes into functional circuit domains (Power Delivery Network, Microcontroller Core, Serial Communication, GPIO Header Matrix) and formulates topological hypotheses.
- **Cascading Fault Localization & NMIM**: Analyzes voltage drop cascades (e.g. regulator pass-element short exposing 5V silicon to 12V inputs) and prescribes the **Next Most Informative Measurement (NMIM)** before power application.

### C. Hardware-in-the-Loop (HIL) & Certification Layer
- **Serial Telemetry Bridge**: Connects to physical USB-Serial multimeter instruments or calibrated boundary-scan bridges with strict packet framing and timeout safeguards.
- **Empirical Electronic Life Index (ELI)**: Deterministic survivability scoring (0–100%) calculated directly from power rail stability, bus integrity, and thermal condition.
- **Resurrection Certification**: Generates auditable digital certificates upon successful bench verification, documenting verified rails, embodied carbon saved (kg CO2e), and diverted e-waste (grams).

---

## 3. The 10-Stage Patient Lifecycle

```mermaid
flowchart TD
    A["1. Patient Admission\n(Upload Image / Bench Preset)"] --> B["2. Optical Vision Scan\n(YOLOv8 22-Class Detection)"]
    B --> C["3. Silkscreen Neural OCR\n(RapidOCR PP-OCRv6 Text Extraction)"]
    C --> D["4. Semiconductor Matching\n(RE-ECD Database & Datasheet Engine)"]
    D --> E["5. Digital Twin & System Map\n(Force-Directed Graph & Subsystems)"]
    E --> F["6. Electronic Life Index (ELI)\n(Empirical Subsystem Vitals)"]
    F --> G["7. Clinical Triage & NMIM\n(Cascading Risk & Probe Selection)"]
    G --> H["8. Autonomous Consultation\n(Interactive Diagnostic Assistant)"]
    H --> I["9. Surgical Rework & HIL Test\n(Pin-Compatible Alts & Bench Verification)"]
    I --> J["10. Resurrection Certification\n(Second-Life Role & EMR Export)"]
```

---

## 4. Hardware-in-the-Loop (HIL) Instrumentation

RE:BOOT supports bench data acquisition through its serial telemetry bridge:

- **Baud Rate**: 115,200 baud
- **Framing**: JSON telemetry over newline-terminated serial stream
- **Supported Voltage Rails**:
  - `5V_MAIN` (Tolerance: ±5.0%)
  - `3V3_AUX` (Tolerance: ±5.0%)
  - `VIN_RAW` (Tolerance: ±25.0%)
- **Data Provenance Labels**:
  - `PHYSICAL_MEASUREMENT`: Acquired via calibrated USB probe
  - `MANUAL_MEASUREMENT`: Entered by bench technician
  - `SIMULATED_MEASUREMENT`: Output from boundary-scan simulator (explicitly barred from physical certification)

---

## 5. Quick Start Guide

### Prerequisites
- Python 3.10+ (Python 3.11 recommended)
- Node.js 18+ and npm
- Git

### One-Click Launch (Windows)
Double-click `run_reboot.bat` or run:
```cmd
run_reboot.bat
```
This automatically launches the FastAPI backend on `http://127.0.0.1:8000` and the Vite frontend on `http://localhost:5173`.

### Manual Step-by-Step Launch

#### 1. Backend Setup
```bash
cd backend
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
# source .venv/bin/activate

pip install -r ../requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

#### 2. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Navigate to `http://localhost:5173` in your browser.

---

## 6. REST API Reference

The backend exposes an interactive OpenAPI specification at `http://127.0.0.1:8000/docs`. Key routes include:

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/api/analysis/scan` | Submits a PCB image and runs YOLO detection, OCR, and diagnosis |
| `GET` | `/api/analysis/sessions` | Lists all stored diagnostic patient records |
| `GET` | `/api/analysis/session/{id}` | Retrieves full diagnostic data by patient ID |
| `GET` | `/api/analysis/model-status` | Reports YOLO model availability and RapidOCR engine status |
| `GET` | `/api/analysis/datasheet/{part}` | Retrieves verified semiconductor specifications and pinouts |
| `GET` | `/api/analysis/hil/ports` | Scans available USB-Serial COM ports |
| `POST` | `/api/analysis/hil/connect` | Connects to a physical HIL probe or calibrated bridge |
| `POST` | `/api/analysis/hil/evaluate` | Evaluates raw electrical measurements against safety limits |
| `POST` | `/api/analysis/hil/post-repair-verify` | Certifies post-repair telemetry and generates a Resurrection Certificate |
| `POST` | `/api/analysis/chat` | Queries the autonomous diagnostic assistant |

---

## 7. Testing & Verification Suites

RE:BOOT contains comprehensive unit, validation, and end-to-end integration test suites:

```powershell
# 1. Phase 8 Safety & Hardened Validation Suite (11/11 tests pass)
python backend/tests/test_phase8_validation.py

# 2. Full End-to-End Pipeline (Preset scans, test_board.jpg YOLO inference, chat)
python backend/run_full_suite.py

# 3. Multi-Board Microsecond Benchmark (5 board architectures)
python backend/multi_board_evaluator.py

# 4. Frontend Production Build (TypeScript compilation and bundle verification)
npm --prefix frontend run build
```

---

## 8. Repository Layout

```
reboot/
├── backend/                      # FastAPI Python Application
│   ├── api/analysis.py           # Session store, scan, HIL telemetry, datasheet, ports & verify endpoints
│   ├── hardware/                 # HIL Diagnostic Engine, Multimeter Bridge & Serial Telemetry Bridge
│   ├── schemas/models.py         # Pydantic schemas for ElectronicPatient, Datasheets, CascadingRisk & Certificates
│   ├── multi_board_evaluator.py  # Monotonic microsecond benchmark & negative safety suite
│   ├── tests/                    # Automated validation test suite (test_phase8_validation.py)
│   └── vision/                   # PCBSegmenter (contour isolation & perspective warping)
├── frontend/                     # React 18 + Vite + TypeScript + Tailwind CSS
│   ├── src/components/           # Navbar, HeroSection, ProcessTimeline, SDGImpact, DiagnosticChat, Footer
│   ├── src/modules/analysis/     # Admission, Scanner, Intelligence, DigitalTwin, Vitals, Diagnosis, Surgery, SecondLife
│   ├── src/services/             # Unified API clients (api.ts, rebootAPI.ts, exportPDF.ts) & TypeScript types
│   ├── src/demo/                 # DemoController (instant phase jumps) & demoEngine
│   └── src/pages/                # Landing.tsx & Analysis.tsx (Mission-Control Command Center)
├── ai_engine/                    # Neural & Semantic Diagnostic Engines
│   ├── vision/                   # PCBDetector (YOLOv8 + RapidOCR PCBMarkingAnalyzer)
│   ├── datasheet/                # IntelligentDatasheetEngine (JEDEC specs, pinouts, absolute max)
│   ├── circuit/                  # CircuitUnderstandingEngine (Topology hypotheses & Ref-Des OCR)
│   ├── health_engine/            # HealthAnalyzer & ResurrectionAssessor (Certification & ELI)
│   ├── diagnosis/                # FaultLocalizationEngine & MultiModalFaultEngine (Cascading triage)
│   └── digital_twin/             # ComponentDatabase (RE-ECD 30 verified records)
├── data/                         # RE-ECD verified dataset (reboot_component_dataset.json)
├── models/                       # Pre-trained YOLOv8 detection weights (best.pt)
├── DEMO_GUIDE.md                 # Complete presentation script & bench testing guide
├── PHASE9_ENGINEERING_REPORT.md  # Engineering audit report & verification log
├── PROJECT_SUMMARY.md            # Comprehensive project architecture specification
├── run_reboot.bat                # Single-click launch script
└── LICENSE                       # MIT License with Electrical & Physical Rework Waiver
```

---

## 9. Safety & Physical Rework Notice

> [!CAUTION]
> **Electrical Safety Warning**: RE:BOOT is an engineering and research triage tool. Reworking printed circuit boards involves high temperatures, soldering equipment, flux fumes, and potential exposure to high voltages or short-circuit energy. Always verify cold ground impedance with an unpowered multimeter before connecting power. Never use this software for medical, automotive, aerospace, or life-critical applications. See [`LICENSE`](LICENSE) for complete terms.

---

## 10. License

This project is licensed under the **MIT License with Electrical Safety and Physical Rework Waiver**. See the [`LICENSE`](LICENSE) file for the complete terms and disclaimers.
