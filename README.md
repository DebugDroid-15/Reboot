# RE:BOOT — AI-Powered Electronic Resurrection & Circular Intelligence

> *"Treat every circuit like a patient: Diagnose it before you declare it dead. Give it a heart transplant, put it on a ventilator, revive what still works — because not every dead board needs a funeral."*

---

## Overview

RE:BOOT is an autonomous, component-aware electronic diagnosis, triage, and resurrection platform. It bridges high-resolution optical computer vision, semiconductor knowledge bases, and physical hardware-in-the-loop (HIL) instrumentation to evaluate discardable electronics and divert them from landfills into certified second-life applications.

---

## Quick Start (Single Command)

Launch both the FastAPI backend and React frontend with:

```cmd
run_reboot.bat
```

- **Frontend Application**: `http://localhost:5173`
- **Backend API Documentation**: `http://127.0.0.1:8000/docs`
- **Detailed Demonstration Walkthrough**: See [`DEMO_GUIDE.md`](./DEMO_GUIDE.md)

---

## Architecture

RE:BOOT operates across three integrated intelligence layers:

1. **Optical Intelligence Layer**:
   - 22-class YOLOv8 object detection localizing components in ~370ms.
   - RapidOCR PP-OCRv6 neural scene text recognition extracting silkscreen reference designators (`R1`, `C3`, `U1`, `3V3`, `5V`, `GND`) and laser-etched IC part numbers.
2. **Electronic Intelligence Layer**:
   - 30-record verified RE-ECD semiconductor knowledge base.
   - Intelligent Datasheet Engine retrieving pinouts, absolute maximum ratings, thermal rework windows, and pin-compatible drop-in alternatives.
   - Circuit Understanding Engine formulating topological hypotheses.
   - Fault Localization Engine with Next Most Informative Measurement (NMIM) and cascading failure risk analysis.
3. **Hardware & Certification Layer**:
   - Hardware-in-the-Loop (HIL) USB-Serial and multimeter telemetry bridge.
   - Grounded Electronic Life Index (ELI) evaluating post-repair survival.
   - Official Resurrection Certification with carbon offset and e-waste diversion metrics.

---

## Validation & Verification

Run all test suites locally:

```powershell
# Phase 8 Hardened Validation Suite (11/11 tests pass)
python backend/tests/test_phase8_validation.py

# Full End-to-End Test Suite (5/5 pipelines pass)
python backend/run_full_suite.py

# Multi-Board Monotonic Engineering Benchmark (5 architectures)
python backend/multi_board_evaluator.py

# Production Frontend Build
npm --prefix frontend run build
```

---

## Documentation

- [`DEMO_GUIDE.md`](./DEMO_GUIDE.md): Step-by-step presentation script and evaluation flow.
- [`PHASE9_ENGINEERING_REPORT.md`](./PHASE9_ENGINEERING_REPORT.md): Complete productization, testing, and UI integration report.
- [`PROJECT_SUMMARY.md`](./PROJECT_SUMMARY.md): Comprehensive system specification and milestone history.
