# PROJECT SUMMARY: RE:BOOT

**Current Status Date:** November 2026  
**Core Mission:** Component-aware, AI-powered diagnostic and resurrection framework for discarded/obsolete electronics (PCBs as "electronic patients").

---

## 1. Project Architecture Overview

The system is organized into a full-stack, real-time diagnostic architecture:

```
reboot/
├── frontend/               # React (Vite + TypeScript + Tailwind + Framer Motion)
│   ├── src/components/     # Telemetry panels, Digital Twin, Vitals Monitor, Chat
│   ├── src/modules/        # Dynamic intelligence views & mission control UX
│   └── src/demo/           # DemoController & hardware preset orchestrators
├── backend/                # FastAPI Application (Python)
│   ├── api/analysis.py     # Primary /api/analysis/scan and /api/analysis/chat endpoints
│   ├── vision/             # PCB segmentation & perspective correction
│   └── schemas/models.py   # ElectronicPatient schema & telemetry data models
├── ai_engine/              # Deep Learning & Heuristic Reasoning Pipeline
│   ├── vision/             # YOLO detector, ComponentValidator, PCB profiles
│   ├── health_engine/      # Electronic Life Index (ELI) & vitals calculator
│   ├── diagnosis/          # FaultEngine (thermal/degradation to rework plan)
│   └── recommendation/     # SecondLifeRecommender (circular economy matching)
└── models/                 # Model storage (YOLO weights: best.pt / yolov8n.pt)
```

---

## 2. Where the Project Stands

### Completed & Functional
1. **End-to-End Diagnostic Pipeline**:
   - Image ingestion via `/api/analysis/scan`.
   - Dynamic evaluation across vision, health, fault diagnosis, and circular recommendations.
   - Live conversational troubleshooting via `/api/analysis/chat`.

2. **Computer Vision Architecture**:
   - **Stage 1 (Segmentation):** `PCBSegmenter` isolates board boundaries and normalizes perspective.
   - **Stage 2 (Enhancement):** Pre-inference contrast and color standardization.
   - **Stage 3 (Inference):** Object detection using YOLO.
   - **Stage 4 (Heuristic Validation):** `ComponentValidator` penalizes hallucinations (checks IC pin density, packaging geometry, LDO aspect ratios).
   - **Stage 5 (Filtering):** Final confidence formula ($C_{\text{final}} = C_{\text{YOLO}} \times V_{\text{score}}$) rejects invalid bounding boxes below threshold.
   - **Stage 6 (Profile/Demo Safeguard):** `pcb_profiles/` fallback coordinates for known boards (Arduino Uno, ESP32, etc.) for high-reliability live demonstrations.

3. **Dynamic Intelligence Engines**:
   - **Health Analyzer (`life_score.py`):** Calculates residual Electronic Life Index (0–100) and subsystem health (Power, Processing, Comm, I/O).
   - **Fault Engine (`fault_engine.py`):** Synthesizes visual anomalies into step-by-step hot-air surgical rework plans.
   - **Second-Life Engine (`second_life_engine.py`):** Recommends secondary IoT, edge computing, or educational reuse paths based on surviving subsystems.

4. **Interactive Mission-Control Frontend**:
   - Real-time patient intake, telemetry HUD, interactive digital twin visualization, surgical instructions, and impact tracking.

---

## 3. Current Configuration & Active Defaults
- **Vision Mode:** Configured to dynamically load YOLO models (`models/best.pt`, fallback paths) with automatic fallback to profile mode if no model weights are found.
- **API Status:** Synchronous/asynchronous image processing returning base64 annotated bounding box overlays directly to the dashboard.

---

## 4. Immediate Next Steps / Roadmap
- **Model Fine-Tuning:** Replace general-purpose fallback weights with a custom-trained PCB dataset on high-frequency SMDs and burnt traces.
- **Hardware-in-the-Loop (HIL):** Add physical electrical probing (multimeter/JTAG/SWD UART diagnostics) alongside optical scans.
- **Expanded Hardware Library:** Generate profiles and heuristics for STM32, Raspberry Pi Pico, and industrial PLCs.
