import time
import pytest
from core.base_page import BasePage
from core.screen_recorder import screen_recorder


# Automatically capture screenshot on failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    result = outcome.get_result()

    if result.when == "call" and result.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshot_name = f"screenshot_{item.name}.png"
            driver.save_screenshot(screenshot_name)
            print(f"\n[!] Saved screenshot: {screenshot_name}")


def test_login(driver):
    recorder = screen_recorder()
    recorder.start_recording()
    driver.get("https://toolsherd.netlify.app")
    page = BasePage(driver)

   
    # Improved: search for element using AI with retry + structured error
 

    coding_button = page.find_with_ai("coding category button", retries=2)

    if coding_button:
        try:
            coding_button.click()
            print("[+] Successfully clicked Coding button")
        except Exception as e:
            pytest.fail(f"Found 'coding button' but click failed: {e}")
    else:
        pytest.fail("AI could not locate 'coding button'")

    time.sleep(3)
    recorder.stop_recording()
    recorder.save_video("my_test_video.avi")


def test_login_fail(driver):
    driver.get("https://toolsherd.netlify.app")
    # This test intentionally fails to test screenshot + logging
    pytest.fail("Intentional failure to test screenshot capture")
