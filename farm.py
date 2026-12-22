import os
import json
import time
from playwright.sync_api import sync_playwright

GAME_URL = "https://onemorefloorplay.com/"
# ตั้งเวลาเปิดเกมทิ้งไว้ต่อรอบ (วินาที) 300 = 5 นาที
STAY_SECONDS = int(os.environ.get("STAY_SECONDS", "300"))

def run():
    storage_state_env = os.environ.get("GAME_STORAGE_STATE")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = None
        try:
            if storage_state_env:
                state_dict = json.loads(storage_state_env)
                context = browser.new_context(
                    storage_state=state_dict,
                    viewport={"width": 1280, "height": 720}
                )
            else:
                context = browser.new_context(viewport={"width": 1280, "height": 720})

            page = context.new_page()
            print(f"กำลังเปิดเกม: {GAME_URL}")
            page.goto(GAME_URL, wait_until="networkidle", timeout=60000)

            # รอให้เกมโหลดเสร็จ 5 วินาที แล้วถ่ายรูปตอนเข้า
            time.sleep(5)
            page.screenshot(path="start.png")

            # ปล่อยให้เกมรันตามเวลาที่ตั้งไว้
            print(f"เปิดเกมทิ้งไว้ {STAY_SECONDS} วินาที...")
            time.sleep(STAY_SECONDS)

            # รอเพิ่มอีก 5 วินาที เผื่อเกมทำ Auto-save รอบสุดท้าย
            time.sleep(5)
            page.screenshot(path="end.png")
            print("จบการทำงานรอบนี้เรียบร้อย")

        finally:
            if context:
                context.close()
            browser.close()

if __name__ == "__main__":
    run()
