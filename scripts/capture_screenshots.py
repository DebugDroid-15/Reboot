import os
import time
from playwright.sync_api import sync_playwright

SCREENSHOTS_DIR = os.path.abspath("screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

def run():
    print(f"[capture] Output directory: {SCREENSHOTS_DIR}")
    with sync_playwright() as p:
        browser = None
        for channel in ["chrome", "msedge"]:
            try:
                browser = p.chromium.launch(channel=channel, headless=True)
                break
            except Exception:
                pass
        if not browser:
            browser = p.chromium.launch(headless=True)

        context = browser.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1.5)
        page = context.new_page()

        # Track console/page errors to guarantee zero runtime errors
        errors = []
        page.on("pageerror", lambda err: errors.append(str(err)))

        # 1. Landing Hero
        print("[capture] 1/8 Landing Hero...")
        page.goto("http://localhost:5173", wait_until="networkidle")
        time.sleep(2)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "01_landing_hero.png"))

        # 2. Landing Technology & Impact
        print("[capture] 2/8 Landing Architecture...")
        tech_elem = page.locator("#technology")
        if tech_elem.count() > 0:
            tech_elem.scroll_into_view_if_needed()
            time.sleep(1.5)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "02_landing_technology.png"))

        # 3. Diagnostic Command Center: Admission
        print("[capture] 3/8 Patient Admission...")
        page.goto("http://localhost:5173/analysis", wait_until="networkidle")
        time.sleep(2)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "03_patient_admission.png"))

        # 4. Trigger Live YOLOv8 Sample Scan (with fallback to preset)
        print("[capture] 4/8 Running Live YOLOv8 Sample Scan...")
        sample_btn = page.locator("button:has-text('Run Live YOLOv8 Sample Scan')")
        if sample_btn.count() > 0:
            sample_btn.first.click()
            # Wait for YOLO + RapidOCR response and phase transition
            page.wait_for_selector("#phase-intelligence h2", timeout=120000)
            time.sleep(2)
        else:
            preset_btn = page.locator("text='Arduino Uno (Power Sag)'")
            if preset_btn.count() > 0:
                preset_btn.first.click()
                time.sleep(2)

        # Component Intelligence & OCR
        comp_tab = page.locator("button:has-text('Components & OCR')")
        if comp_tab.count() > 0:
            comp_tab.first.click()
            time.sleep(1.5)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "04_component_intelligence.png"))

        # 5. Digital Twin & HIL Telemetry
        print("[capture] 5/8 Digital Twin & HIL...")
        twin_tab = page.locator("button:has-text('Digital Twin & HIL')")
        if twin_tab.count() > 0:
            twin_tab.first.click()
            time.sleep(2)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "05_digital_twin_and_hil.png"))

        # 6. Clinical Triage & Vitals
        print("[capture] 6/8 Clinical Triage...")
        triage_tab = page.locator("button:has-text('Diagnostic Triage')")
        if triage_tab.count() > 0:
            triage_tab.first.click()
            time.sleep(1.5)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "06_clinical_triage.png"))

        # 7. Surgery & Rework Protocol
        print("[capture] 7/8 Hardware Surgery...")
        surgery_tab = page.locator("button:has-text('Surgery & Rework')")
        if surgery_tab.count() > 0:
            surgery_tab.first.click()
            time.sleep(1.5)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "07_hardware_surgery.png"))

        # 8. Second Life & Circular Valuation
        print("[capture] 8/8 Second Life Valuation...")
        second_life_tab = page.locator("button:has-text('Second Life')")
        if second_life_tab.count() > 0:
            second_life_tab.first.click()
            time.sleep(1.5)
        page.screenshot(path=os.path.join(SCREENSHOTS_DIR, "08_second_life_valuation.png"))

        browser.close()
        if errors:
            print(f"[capture] WARNING - Page errors detected: {errors}")
        else:
            print("[capture] Zero page runtime errors detected!")
        print("[capture] All 8 screenshots captured successfully!")

if __name__ == "__main__":
    run()
