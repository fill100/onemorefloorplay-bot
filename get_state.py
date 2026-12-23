from playwright.sync_api import sync_playwright

with sync_playwright() as p:
  browser = p.chromium.launch(headless=False)
  context = browser.new_context()
  page = context.new_page()
  page.goto("https://onemorefloorplay.com/")
  input("ล็อกอินหรือโหลดเซฟให้เสร็จ แล้วกด Enter ในหน้านี้...")
  context.storage_state(path="state.json")
  browser.close()
