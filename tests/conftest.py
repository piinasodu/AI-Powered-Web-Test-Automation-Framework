import pytest
from core.driver import get_driver
from core.screen_recorder import screen_recorder
import os

@pytest.fixture(scope="function")
def driver(request):
    driver = get_driver()
    yield driver

    if hasattr(request.node, 'rep_call') and request.node.rep_call.failed:
        screenshots_dir = "screenshots"
        if not os.path.exists(screenshots_dir):
            os.makedirs(screenshots_dir)
        test_name = request.node.nodeid.replace("::", "_").replace("/", "_")
        screenshot_path = os.path.join(screenshots_dir, f"{test_name}_failure.png")
        driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved to {screenshot_path}")
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
