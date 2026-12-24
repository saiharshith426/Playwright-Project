# Python Playwright Project

This is my beginner-level automation testing project using **Python, Playwright, and Pytest**.

I created this project to practice web automation and understand how to build test cases using the Page Object Model (POM).

### Website Tested
[Tricentis Demo Web Shop](https://demowebshop.tricentis.com/)

### Tools & Technologies
- Python
- Playwright
- Pytest
- Page Object Model (POM)
- Allure Reports
- Git & GitHub

### Test Scenarios
- Home page
- Login
- Registration
- Product details
- Add to cart
- Shopping cart
- Guest checkout

### Project Structure
```text
Python-Playwright/
├── pages/
├── tests/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

### How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Playwright browser:

```bash
python -m playwright install chromium
```

Run all tests:

```bash
python -m pytest
```

### Test Results

Currently, the project contains **18 test cases**, and all 18 are passing.

This project is part of my learning journey in software testing and automation.
