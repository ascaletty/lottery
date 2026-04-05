from playwright.sync_api import sync_playwright
import time
from datetime import datetime, timezone
TARGET= datetime(2026,2,22,7,0,0,0)
import re
from playwright.sync_api import Playwright, sync_playwright, expect

def wait_until(target):
    while True:
        now = datetime.now()
        delta = (target - now).total_seconds()
        if delta <= 0:
            break
        if delta > 1:
            time.sleep(delta - 0.5)
        else:
            time.sleep(0.001)

with sync_playwright() as p:
    browser = p.chromium.launch(
    headless=False,
    args=[
        "--disable-blink-features=AutomationControlled",
        "--no-sandbox",
        "--disable-dev-shm-usage"
    ]
)

    context = browser.new_context()
    page = context.new_page()

    page.goto("https://accounts.google.com")
    print("Log in manually")
    input()
    page.goto("https://docs.google.com/forms/d/e/1FAIpQLSePaFki3HmKXOzZ1ekKreN_oK3yac1I7ZDTHRJxoNphArMnYQ/viewform")
    page.get_by_role("textbox", name="Group Name Required question").fill("Bills Backup Bench")

    page.get_by_role("textbox", name="Group Contact Name Required").fill("Aaron Scaletty")

    page.get_by_role("textbox", name="Contact Email Required").fill("ascaletty23@gmail.com")

    page.get_by_role("textbox", name="Contact Phone Number Required").fill("913-957-5374")
    
    wait_until(TARGET)

    page.get_by_role("button", name="Submit").click()
    print(f"submitted at {datetime.now()}")
    # page.wait_for_timeout(10 * 60 * 1000)  # wait up to 10 min

    context.storage_state(path="state.json")
    context.close()
    browser.close()

