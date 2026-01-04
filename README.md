![Python](https://img.shields.io/badge/Python-3.11-blue)
![Selenium](https://img.shields.io/badge/Selenium-4.15.0-green)
![Pytest](https://img.shields.io/badge/Pytest-8.0.0-orange)


Selenium Test Automation Framework (Pytest)

This project is a simple but scalable **test automation framework** built with **Selenium WebDriver**, **Pytest**, and **Allure Reporting**.  
It demonstrates good QA automation practices such as **Page Object Model (POM)**, **explicit waits**, **logging**, and **automatic screenshots on failure**.

---

Features

- Selenium WebDriver with Python
- Pytest as the test runner
- Page Object Model (POM) design pattern
- Explicit waits for stability
- Centralized configuration management
- Logging for test execution tracking
- Allure reports with automatic screenshots
- Positive and negative login test scenarios
- Parameterized tests for multiple data sets

---

Tech Stack

- Python 3.14
- Selenium WebDriver
- Pytest
- Allure Reports
- Chrome Browser

---

Project Structure

project-root/
│
├── pages/
│ ├── base_page.py # Common reusable Selenium actions
│ └── login_page.py # Login page actions and locators
│
├── tests/
│ └── test_login.py # Login test cases
│
├── utils/
│ ├── config.py # Test configuration (URL, credentials)
│ └── logger.py # Logging configuration
│
├── conftest.py # Pytest fixtures & hooks
├── pytest.ini # Pytest configuration
├── requirements.txt # Project dependencies
└── README.md # Project documentation

---

Run tests with verbose output:
-pytest -v

Allure Report
Generate Allure Results
-pytest --alluredir=allure-results

View Allure Report
-allure serve allure-results

Test Coverage
Positive Scenario:
-Valid user logs in successfully

Negative Scenarios:
-Locked-out user
-Invalid username
-Empty username
-Empty password
(Tests are data-driven using pytest parameterization.)

Framework Design Pattern:
Page Object Model (POM) is used to:
    -Improve maintainability
    -Reduce code duplication
    -Separate test logic from UI logic


Logging:
Logs are generated during test execution
Helps in debugging failed tests
Logs capture:
    -Test start
    -Actions performed
    -Test success or failure


Author:
Prince Ejike-Uju
QA / Test Automation Engineer


License:
This project is for learning and demonstration purposes.