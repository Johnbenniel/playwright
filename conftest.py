import pytest
import os
from playwright.sync_api import sync_playwright

@pytest.fixture
def page():
    headless = os.getenv("CI", "false").lower() == "true"  # Headless in CI, visible locally
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page()
        yield page
        browser.close()
