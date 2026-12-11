import asyncio
from pathlib import Path

from playwright.async_api import async_playwright


PROJECT_DIR = Path(__file__).resolve().parents[1]
SCREENSHOT_PATH = PROJECT_DIR / "reporting" / "Dashboard_Screenshot.png"


async def capture():
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
        await page.goto("http://127.0.0.1:5000/", wait_until="networkidle")
        await page.screenshot(
            path=str(SCREENSHOT_PATH),
            full_page=True,
        )
        await browser.close()


asyncio.run(capture())
