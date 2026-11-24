# RE:BOOT — DEMONSTRATION & BENCH VALIDATION GUIDE

This guide provides a step-by-step walkthrough for demonstrating RE:BOOT at SIH, technical jury evaluations, or autonomous bench tests.

---

## 1. Quick Launch

Launch both the backend API and frontend development server with a single command:

```cmd
run_reboot.bat
```

Or manually:
- **Backend**: `cd backend && python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload`
- **Frontend**: `cd frontend && npm run dev`
- **Application URL**: `http://localhost:5173`

---

## 2. Demonstration Flow

### Stage 1: Mission-Control Landing & Core Architecture (`/`)
1. Navigate to `http://localhost:5173`.
2. Observe the dark electronics laboratory aesthetic:
   - **Hero Section**: High-level problem statement and electronic resurrection thesis.
   - **How It Works (`#how-it-works`)**: 5-step autonomous intelligence pipeline.
   - **Core Architectural Pillars (`#technology`)**:
     - *YOLOv8 + RapidOCR*: Optical detection and silkscreen reference designator extraction.
     - *RE-ECD Knowledge Base*: Semiconductor datasheets and pin-compatible drop-in alternatives.
     - *Hardware-in-the-Loop (HIL)*: USB-Serial multimeter telemetry and rail probing.
     - *Resurrection Certification*: Grounded Electronic Life Index (ELI).
   - **Global SDG Impact Matrix (`#impact`)**: Measurable alignment with SDGs 12, 9, 13, and 4.
3. Click **"Launch Diagnostic Center"** or **"Analyze Board"** to transition to `/analysis`.

---

### Stage 2: Electronic Patient Admission (`/analysis`)
The Diagnostic Command Center features an interactive top status bar and stage stepper.
You have two options for admission:
1. **Option A (Quick Bench Presets)**:
   - Click any preset card:
     - `Arduino Uno (Power Sag)`: Simulates AMS1117 regulator failure (ELI drops to 48%).
     - `Arduino Uno (Healthy)`: Nominal baseline (ELI 92%).
     - `Arduino Mega (Bus Fault)`: Communication rail breakdown.
     - `ESP32 (Thermal Degradation)`: Aging across passive networks.
2. **Option B (Physical Optical Ingestion)**:
   - Drag and drop or upload `test_board.jpg` from the project root.
   - YOLOv8 localizes 32+ physical components in ~370ms.
   - RapidOCR reads laser etchings and silkscreen text.

---

### Stage 3: Interactive Phase Navigation Stepper
Unlike linear slideshows, the technician can freely jump between any diagnostic phase using the top horizontal bar:
- `Admission`
- `Optical Scan`
- `Components & OCR`
- `Digital Twin & HIL`
- `Vitals & ELI`
- `Diagnostic Triage`
- `Surgery & Rework`
- `Second Life`

Or click **"Auto Demo"** to run a fast-paced 18-second presentation walkthrough.

---

### Stage 4: Component Intelligence & Neural OCR Markings
- View the localized components with confidence metrics and package geometry.
- Click any verified semiconductor (e.g. **AMS1117-5.0** or **ATmega328P**) to inspect its technical datasheet:
  - Absolute maximum ratings.
  - Safe soldering temperature profiles (340°C - 360°C).
  - Pinout assignments.
  - Known electrical failure modes.

---

### Stage 5: Digital Twin Topology Graph & Structural HIL Telemetry
Use the toggle buttons (`Unified Stack`, `Graph Only`, `System Map & HIL`):
1. **Force-Directed Graph**: Visualizes active net relationships, power trees, and bus connections.
2. **System Map**: Displays functional board sections (Power, Processing, Comms, GPIO).
3. **HIL Multimeter Strip**:
   - Shows live rail measurements (`5V_MAIN`, `3V3_AUX`, `VIN_RAW`).
   - Flags out-of-tolerance rails with color-coded warning/fault badges.

---

### Stage 6: Health Index & Vitals Monitor
- Inspect the **Electronic Life Index (ELI)** dial (0–100%).
- View subsystem health scores:
  - Power Delivery Subsystem.
  - Core Processing RISC Subsystem.
  - High-Speed Communications Subsystem.
  - Thermal Dissipation Network.

---

### Stage 7: Clinical Observation & Triage
- Review the explainable diagnostic evidence trace.
- Inspect the **Root Cause Hypothesis**: Primary failure identified with differential alternatives.
- **Cascading Failure Propagation Risk**: Shows failure trajectory (e.g. `AMS1117 → 5V Rail Sag → ATmega328P Brownout`) with required isolation safeguards.
- **Next Most Informative Measurement (NMIM)**: Guidance on the single next probe point to resolve ambiguity.

---

### Stage 8: Autonomous AI Diagnostic Consultation
- Under the Medical Report, click **"Launch Autonomous Diagnostic Consultation"**.
- An embedded AI specialist performs automated root-cause analysis, reflow profile calculations, and economic salvage valuation in real time.

---

### Stage 9: Intelligent Surgery Plan & Bench Rework Verification
1. Review the step-by-step surgical rework protocol:
   - JEDEC thermal reflow dwell times.
   - Preserved healthy silicon to protect from thermal bleed.
   - Certified pin-compatible drop-in alternatives (e.g. LM1117, TLV1117).
2. Click **"Verify Rework on Bench"**:
   - Select instrumentation source (`Manual DMM`, `USB-Serial Probe`, or `Calibrated HIL`).
   - Confirm post-rework rails (e.g. 5.01V, 3.32V, 9.05V).
   - Click **"Certify Post-Repair Telemetry"**.
   - Immediate certification confirmation is returned.
   - ELI jumps to **92%+**.
   - The official **Resurrection Certificate** appears inside the plan with certificate ID, carbon saved (kg CO2e), and diverted e-waste (grams).

---

### Stage 10: Second-Life Circular Economy Recommendation
- View optimal reuse role (e.g., *Automated Hydroponics Controller*, *STEM Robotics Platform*).
- Economic ROI: Preserved salvage value vs replacement cost.
- Click **"Export EMR"** in the top header to generate an auditable Electronic Medical Record.

---

## 3. Automated Validation Test Execution

To prove all systems pass with 100% test coverage before a demonstration:

```powershell
# Phase 8 Hardened Validation Suite (11/11 tests)
python backend/tests/test_phase8_validation.py

# Full End-to-End Test Suite (5/5 pipelines including live YOLOv8 inference)
python backend/run_full_suite.py

# Multi-Board Engineering Benchmark (5 architectures)
python backend/multi_board_evaluator.py

# Frontend Build Verification (TypeScript & Vite)
npm --prefix frontend run build
```
