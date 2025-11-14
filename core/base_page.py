from bs4 import BeautifulSoup
from ai.locator_ai import ask_ai
from selenium.webdriver.common.by import By
class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def find_with_ai(self, target_text):
        # get page HTML
        html = self.driver.page_source
        soup = BeautifulSoup(html, "html.parser")

        # ask AI for CSS selector
        selector = ask_ai(str(soup), target_text)
        print("AI suggested selector:", selector)

        # try locating using AI-generated selector
        try:
            return self.driver.find_element(By.CSS_SELECTOR, selector)
        except:
            return None
