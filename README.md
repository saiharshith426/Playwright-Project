# Python Playwright Project

This is my beginner-level automation testing project using **Python, Playwright, and Pytest**.

I created this project to practise web automation and understand how to build reusable test cases using the Page Object Model (POM).

### Website Tested
[Tricentis Demo Web Shop](https://demowebshop.tricentis.com/)

### Tools & Technologies
- Python
- Playwright
- Pytest
- Page Object Model (POM)
- Claude AI and Playwright MCP
- Git & GitHub
- Jenkins

### Test Scenarios
- Home page
- Login
- Registration
- Product details
- Add to cart
- Shopping cart
- Guest checkout

### AI-Assisted Testing
- Generated registration test cases using Claude AI.
- Used Playwright MCP for browser inspection and locator identification.
- Maintained test case documentation in Excel.

### Project Structure
```text
Python-Playwright/
├── ai_testing/
├── pages/
├── tests/
├── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
├── Jenkinsfile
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

### CI/CD – Jenkins
- Connected the GitHub repository to Jenkins.
- Configured a Jenkins pipeline using Jenkinsfile.
- Automated test execution through Jenkins.
- Published HTML test reports and archived build artifacts.

### Test Results
- **26 automated test cases**
- Latest Jenkins build: **Build #7 – SUCCESS**
- 26 passed, 0 failed.

This project is part of my learning journey in software testing and automation.

### Development Workflow

1. Create a feature branch from `main`.
2. Make the required code or documentation changes.
3. Run the automated tests.
4. Commit and push the changes to GitHub.
5. Create a Pull Request to merge the branch into `main`.