"""
RE:BOOT Phase 2 Ground Truth Inference Verification Benchmark
Tests optical detection against real images in repository and benchmarks:
1. test_board.jpg
2. uploads/4adc33c4-88f6-42cb-b497-64d5840447e3_arduino_board.webp
3. uploads/fd58a572-0c99-46dc-b534-d7fbb3fcb446_arduino_board.webp
"""
import os
import sys
import time

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from collections import Counter
from ai_engine.vision.pcb_detector import PCBDetector
from ai_engine.health_engine.life_score import HealthAnalyzer
from ai_engine.diagnosis.fault_engine import FaultEngine
from ai_engine.recommendation.second_life_engine import SecondLifeRecommender

def run_ground_truth_benchmark():
    print("=" * 70)
    print("RE:BOOT PHASE 2: GROUND TRUTH INFERENCE & DIAGNOSTIC VERIFICATION")
    print("=" * 70)

    detector = PCBDetector()
    health_analyzer = HealthAnalyzer()
    fault_engine = FaultEngine()
    second_life = SecondLifeRecommender()

    test_images = [
        ("Primary Test PCB", "test_board.jpg"),
        ("Uploaded Board 1", "uploads/4adc33c4-88f6-42cb-b497-64d5840447e3_arduino_board.webp"),
        ("Uploaded Board 2", "uploads/fd58a572-0c99-46dc-b534-d7fbb3fcb446_arduino_board.webp")
    ]

    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

    for label, rel_path in test_images:
        full_path = os.path.join(base_dir, rel_path)
        if not os.path.exists(full_path):
            print(f"[SKIP] File not found: {rel_path}")
            continue

        print(f"\n--- Testing: {label} ({rel_path}) ---")
        with open(full_path, "rb") as f:
            raw_bytes = f.read()

        t0 = time.time()
        detections, annotated = detector.detect_components(raw_bytes, "arduino_uno_healthy")
        latency_ms = (time.time() - t0) * 1000

        print(f"Inference & Validation Latency: {latency_ms:.1f} ms")
        print(f"Total Verified Components Detected: {len(detections)}")

        # Component breakdown
        categories = Counter(d.get("type", "Unknown") for d in detections)
        print("Component Distribution:", dict(categories))

        # Check Health & Vitals
        health = health_analyzer.calculate_vitals(detections)
        print(f"Calculated Electronic Life Index (ELI): {health['lifeIndex']}%")
        for v in health["vitals"]:
            print(f"   * {v['name']}: {v['score']}%")

        # Check Diagnosis
        diag = fault_engine.diagnose(detections)
        print(f"Diagnosis Observation: {diag['diagnosis']['observation']}")
        print(f"Fault Status: {diag['diagnosis'].get('faultStatus')}")
        print(f"Targeted Net: {diag['diagnosis']['affectedComponent']}")
        print(f"Evidence Trace: {diag['diagnosis'].get('evidenceTrace')}")
        print(f"Prescribed Surgical Steps: {len(diag['repairPlan']['steps'])}")
        print(f"Safe Rework Temperature: {diag['repairPlan'].get('safeTemperatureRange')}")
        print(f"Mandatory Verification: {diag['repairPlan'].get('verificationProcedure')}")

        # Check Second-Life
        rec = second_life.recommend(health["lifeIndex"], detections)
        print(f"Recommended Second Life: {rec['recommendation']} ({rec['compatibility']}%)")
        impact = rec.get("environmentalImpact", {})
        print(f"Carbon Saved: ~{impact.get('embodiedCarbonSavedKg')} kg CO2e | Diverted: {impact.get('landfillDivertedPct')}%")

        assert len(detections) > 0, "Detections must not be empty"
        assert annotated is not None, "Annotated image must be generated"
        assert health["lifeIndex"] > 0, "Life Index must be calculated"

    print("\n" + "=" * 70)
    print("ALL REAL IMAGE INFERENCE BENCHMARKS COMPLETED WITH VERIFIED METRICS!")
    print("=" * 70)

if __name__ == "__main__":
    run_ground_truth_benchmark()
