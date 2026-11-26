import os
import time
from playwright.sync_api import sync_playwright

SCREENSHOTS_DIR = os.path.abspath("screenshots")
os.makedirs(SCREENSHOTS_DIR, exist_ok=True)

def run():
    print(f"[capture] Output directory: {SCREENSHOTS_DIR}")
    with sync_playwright() as p:
        # Launch using installed system Chrome or Edge
        browser = None
        for channel in ["chrome", "msedge"]:
            try:
                print(f"[capture] Attempting to launch browser via channel: {channel}")
                browser = p.chromium.launch(channel=channel, headless=True)
                break
            except Exception as e:
                print(f"[capture] Channel {channel} failed: {e}")
        
        if not browser:
            print("[capture] Fallback: Launching bundled chromium")
            browser = p.chromium.launch(headless=True)

        context = browser.new_context(viewport={"width": 1920, "height": 1080}, device_scale_factor=1.5)
        page = context.new_page()

        # 1. Landing Hero
        print("[capture] Loading Landing page...")
        page.goto("http://localhost:5173", wait_until="networkidle")
        time.sleep(2)
        p1 = os.path.join(SCREENSHOTS_DIR, "01_landing_hero.png")
        page.screenshot(path=p1)
        print(f"[capture] Saved {p1}")

        # 2. Landing Technology & Impact
        print("[capture] Scrolling to Technology and SDG Impact...")
        tech_elem = page.locator("#technology")
        if tech_elem.count() > 0:
            tech_elem.scroll_into_view_if_needed()
            time.sleep(1.5)
        p2 = os.path.join(SCREENSHOTS_DIR, "02_landing_technology.png")
        page.screenshot(path=p2)
        print(f"[capture] Saved {p2}")

        # 3. Diagnostic Command Center: Admission
        print("[capture] Loading Diagnostic Command Center (/analysis)...")
        page.goto("http://localhost:5173/analysis", wait_until="networkidle")
        time.sleep(2)
        p3 = os.path.join(SCREENSHOTS_DIR, "03_patient_admission.png")
        page.screenshot(path=p3)
        print(f"[capture] Saved {p3}")

        # 4. Trigger Quick Preset Triage: Arduino Uno (Power Sag)
        print("[capture] Triggering Arduino Uno (Power Sag) triage preset...")
        preset_btn = page.locator("text='Arduino Uno (Power Sag)'")
        if preset_btn.count() > 0:
            preset_btn.first.click()
            time.sleep(2)

        # 5. Component Intelligence & OCR Markings
        print("[capture] Switching to Components & OCR tab...")
        comp_tab = page.locator("button:has-text('Components & OCR')")
        if comp_tab.count() > 0:
            comp_tab.first.click()
            time.sleep(1.5)
        p4 = os.path.join(SCREENSHOTS_DIR, "04_component_intelligence.png")
        page.screenshot(path=p4)
        print(f"[capture] Saved {p4}")

        # 6. Digital Twin & HIL Telemetry
        print("[capture] Switching to Digital Twin & HIL tab...")
        twin_tab = page.locator("button:has-text('Digital Twin & HIL')")
        if twin_tab.count() > 0:
            twin_tab.first.click()
            time.sleep(2)
        p5 = os.path.join(SCREENSHOTS_DIR, "05_digital_twin_and_hil.png")
        page.screenshot(path=p5)
        print(f"[capture] Saved {p5}")

        # 7. Clinical Triage & Cascading Risk
        print("[capture] Switching to Diagnostic Triage tab...")
        triage_tab = page.locator("button:has-text('Diagnostic Triage')")
        if triage_tab.count() > 0:
            triage_tab.first.click()
            time.sleep(1.5)
        p6 = os.path.join(SCREENSHOTS_DIR, "06_clinical_triage.png")
        page.screenshot(path=p6)
        print(f"[capture] Saved {p6}")

        # 8. Surgery & Rework Protocol
        print("[capture] Switching to Surgery & Rework tab...")
        surgery_tab = page.locator("button:has-text('Surgery & Rework')")
        if surgery_tab.count() > 0:
            surgery_tab.first.click()
            time.sleep(1.5)
        p7 = os.path.join(SCREENSHOTS_DIR, "07_hardware_surgery.png")
        page.screenshot(path=p7)
        print(f"[capture] Saved {p7}")

        # 9. Second Life & Circular Valuation
        print("[capture] Switching to Second Life tab...")
        second_life_tab = page.locator("button:has-text('Second Life')")
        if second_life_tab.count() > 0:
            second_life_tab.first.click()
            time.sleep(1.5)
        p8 = os.path.join(SCREENSHOTS_DIR, "08_second_life_valuation.png")
        page.screenshot(path=p8)
        print(f"[capture] Saved {p8}")

        browser.close()
        print("[capture] All screenshots captured successfully!")

if __name__ == "__main__":
    run()
