# TODO: Fix AI Selector Generation in Web Test Automation Framework

## Steps to Complete
- [x] Update `ask_ai` function in `ai/locator_ai.py` to preprocess HTML by extracting relevant elements (inputs, buttons, links, selects) and their key attributes (id, class, name, type, text).
- [x] Modify the prompt in `ask_ai` to use the preprocessed data instead of full HTML.
- [x] Add error handling in `ask_ai` to return a fallback CSS selector if AI generation fails.
- [x] Test the changes by running `tests/test_login.py` to ensure selectors are valid and elements are found.
- [x] If issues persist, inspect AI suggestions and refine preprocessing if needed.

## TODO: Add HTML Test Reports and Screenshot-on-Failure

## Steps to Complete
- [x] Update requirements.txt to include pytest, pytest-html, and pytest-selenium.
- [x] Modify tests/test_login.py to remove the manual if __name__ == "__main__" block for proper pytest integration.
- [x] Create tests/conftest.py with a pytest fixture for the driver, including teardown logic to capture screenshots on test failure and save to screenshots/ directory.
- [x] Install new dependencies using pip install -r requirements.txt.
- [x] Run pytest with --html=report.html to generate HTML reports and verify functionality.
- [x] Test screenshot capture on failure by intentionally failing a test and checking the screenshots/ directory.

## TODO: Test the Whole Project

## Steps to Complete
- [x] Run all tests with pytest: `pytest --html=report.html`
- [x] Verify the HTML report is generated in report.html
- [x] Check the screenshots/ directory for any failure screenshots
- [x] Review test results in the HTML report for any failures or issues

## TODO: Enhance AI Selector Generation

## Steps to Complete
- [ ] Extend HTML preprocessing in `ask_ai` to include additional attributes like `aria-label`, `data-*`, `role`, and `title` for better context.
- [ ] Refine the AI prompt to handle more complex selectors, such as CSS combinators or pseudo-classes.
- [ ] Add caching for AI-generated selectors to avoid redundant calls for the same target text on similar pages.
- [ ] Test the enhanced selectors on diverse web pages to ensure improved accuracy and reduce fallback usage.

## TODO: Add Support for Multiple Browsers

## Steps to Complete
- [ ] Update `core/driver.py` to support Firefox and Edge in addition to Chrome using webdriver-manager.
- [ ] Add a configuration option in a new `config.py` file to select the browser (e.g., via environment variable or config file).
- [ ] Modify `tests/conftest.py` to use the configurable driver.
- [ ] Test cross-browser compatibility by running tests on different browsers.

## TODO: Implement Page Object Model (POM)

## Steps to Complete
- [ ] Create a base `Page` class in `core/page.py` with common methods like `wait_for_element`.
- [ ] Refactor `BasePage` to inherit from `Page` and add page-specific methods.
- [ ] Create page classes (e.g., `LoginPage` in `pages/login_page.py`) for better organization.
- [ ] Update tests to use POM for cleaner, more maintainable code.

## TODO: Add Parallel Test Execution

## Steps to Complete
- [ ] Install `pytest-xdist` and add to `requirements.txt`.
- [ ] Update `tests/conftest.py` to support parallel execution with session-scoped fixtures.
- [ ] Run tests with `pytest -n auto` to verify parallel execution.
- [ ] Ensure screenshots and reports handle parallel runs correctly.

## TODO: Improve Fallback Selectors and Error Handling

## Steps to Complete
- [ ] Enhance fallback selectors in `ai/locator_ai.py` to be more context-aware (e.g., based on partial matches in target text).
- [ ] Add retry logic for AI generation failures (e.g., retry up to 3 times with slight prompt variations).
- [ ] Implement better logging in `ai/locator_ai.py` using Python's logging module instead of print statements.
- [ ] Add validation for generated selectors (e.g., check if they match any elements before returning).

## TODO: Add Configuration Management

## Steps to Complete
- [ ] Create `config.py` with settings for AI model path, browser type, timeouts, and other parameters.
- [ ] Update modules to read from config instead of hardcoding values.
- [ ] Support environment variables for overriding config values.
- [ ] Document configuration options in README.md.

## TODO: Integrate Continuous Integration (CI)

## Steps to Complete
- [ ] Create `.github/workflows/ci.yml` for GitHub Actions to run tests on push/PR.
- [ ] Configure the workflow to install dependencies, run pytest, and upload reports/artifacts.
- [ ] Add badges to README.md for build status.
- [ ] Ensure the CI handles headless browser mode for faster execution.

## TODO: Add Performance Monitoring

## Steps to Complete
- [ ] Add timing decorators to measure AI generation time and element finding time.
- [ ] Log performance metrics in test reports.
- [ ] Create a simple dashboard or extend HTML report to show performance data.
- [ ] Optimize slow parts, such as reducing token limits or using faster AI models if available.

## TODO: Expand Test Coverage

## Steps to Complete
- [ ] Add more test cases in `tests/` for different scenarios (e.g., form submissions, navigation, error handling).
- [ ] Include tests for edge cases like missing elements or slow-loading pages.
- [ ] Add unit tests for AI and core modules using pytest.
- [ ] Achieve at least 80% code coverage using `pytest-cov`.

## TODO: Improve Documentation and User Experience

## Steps to Complete
- [ ] Enhance README.md with detailed setup instructions, usage examples, and architecture overview.
- [ ] Add docstrings to all functions and classes for better code documentation.
- [ ] Create a quickstart guide and video tutorial if possible.
- [ ] Add a changelog.md to track improvements and releases.

## Concepts and Modules Used

### Modules:
- **selenium**: Core library for web browser automation, used to control web drivers and interact with web elements.
- **webdriver-manager**: Manages browser driver installations (e.g., ChromeDriver) automatically.
- **beautifulsoup4**: Parses HTML content to extract and preprocess relevant elements for AI processing.
- **gpt4all**: Provides a local AI model (Meta-Llama-3-8B-Instruct) for generating CSS selectors based on HTML summaries.
- **pytest**: Testing framework for running and organizing test cases.
- **pytest-html**: Generates HTML reports from pytest test runs.
- **pytest-selenium**: Integrates Selenium with pytest for better test management.

### Concepts:
- **AI-Powered Locator Generation**: Uses GPT4All to suggest CSS selectors for web elements based on target text and preprocessed HTML, reducing reliance on manual selectors.
- **HTML Preprocessing**: Extracts key attributes (id, class, name, type, text) from relevant HTML elements (inputs, buttons, links, selects) to limit token count and improve AI accuracy.
- **Fallback Selectors**: Provides default CSS selectors if AI generation fails, ensuring test robustness.
- **Pytest Fixtures**: Manages driver setup and teardown, including automatic screenshot capture on test failures.
- **Screenshot-on-Failure**: Captures and saves screenshots to a directory when tests fail for debugging.
- **HTML Test Reports**: Generates detailed HTML reports from pytest runs to visualize test results and issues.
