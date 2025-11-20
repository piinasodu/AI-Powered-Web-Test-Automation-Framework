from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import time
from ai.locator_ai import ask_ai


class BasePage:
    def __init__(self, driver):
        self.driver = driver

  
    # Utility: scroll element into view

    def _scroll_into_view(self, element):
        try:
            self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        except:
            pass

    # Utility: highlight element for debug
   
    def _highlight(self, element, color="yellow", duration=0.4):
        try:
            self.driver.execute_script(
                "arguments[0].style.border='3px solid %s'" % color, element)
            time.sleep(duration)
            self.driver.execute_script(
                "arguments[0].style.border=''", element)
        except:
            pass


    # AI-powered element finder with robustness

    def find_with_ai(self, target_text, retries=3, sleep_between=1):
        """
        Uses AI to extract the best CSS selector from the page and returns element.
        Automatically retries, validates selector, scrolls into view, and highlights result.
        """

        html = self.driver.page_source
        soup = BeautifulSoup(html, "html.parser")

        last_error = None

        for attempt in range(1, retries + 1):

            print(f"\n[AI] Attempt {attempt} → Searching for: {target_text}")

            # Ask AI for selector
            selector = ask_ai(str(soup), target_text)
            print(f"[AI] Suggested selector: {selector}")

            if not selector or not isinstance(selector, str):
                last_error = "AI returned no valid selector."
                time.sleep(sleep_between)
                continue

            # Clean selector (common fix: remove backticks or quotes)
            selector = selector.strip().strip("`").strip('"').strip("'")

            # Try locating with CSS selector
            try:
                element = self.driver.find_element(By.CSS_SELECTOR, selector)
                print("[AI] Element FOUND via CSS")

                # Scroll + highlight
                self._scroll_into_view(element)
                self._highlight(element, color="green")

                return element

            except NoSuchElementException:
                last_error = f"CSS lookup failed: {selector}"
                print("[AI] CSS selector failed.")

            # Try fallback: Convert CSS to a very simple XPath 
            try:
                if selector.startswith("#"):
                    xpath = f"//*[@id='{selector[1:]}']"
                elif selector.startswith("."):
                    cls = selector[1:].split(" ")[0]
                    xpath = f"//*[contains(@class, '{cls}')]"
                else:
                    xpath = None

                if xpath:
                    print(f"[AI] Trying fallback XPath: {xpath}")
                    element = self.driver.find_element(By.XPATH, xpath)
                    self._scroll_into_view(element)
                    self._highlight(element, color="orange")
                    print("[AI] Element FOUND via fallback XPath")
                    return element

            except Exception:
                pass

            # Wait before retrying
            time.sleep(sleep_between)

        # If all fail → return None
        print(f"[AI] FAILED to locate element after {retries} attempts → {target_text}")
        print(f"Last error: {last_error}")

        return None
