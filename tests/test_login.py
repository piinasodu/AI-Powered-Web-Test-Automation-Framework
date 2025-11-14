from core.base_page import BasePage
import time

def test_login(driver):
    driver.get("https://toolsherd.netlify.app")

    page = BasePage(driver)

    # Try to find username input using AI description
    username = page.find_with_ai("coding button")
    if username:
        username.click()
    else:
        assert False, "coding button not found"

    # Try password field
    #password = page.find_with_ai("password field")
    #password.send_keys("password123")

    # Try login button
    #login_btn = page.find_with_ai("login button")
    #login_btn.click()

    time.sleep(8)

def test_login_fail(driver):
    driver.get("https://toolsherd.netlify.app")

    # Directly assert False to trigger failure and screenshot
    assert False, "Intentional failure to test screenshot capture"
    
