
import pytest
import os


@pytest.fixture
def app_url():
    return "https://demowebshop.tricentis.com/"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")

        if page:
            os.makedirs("screenshots", exist_ok=True)

            screenshot_path = os.path.join(
                "screenshots",
                f"{item.name}.png"
            )

            page.screenshot(path=screenshot_path)

            print(f"\nScreenshot saved: {screenshot_path}")

            
#  python -m pytest --alluredir=allure-results
#   allure generate allure-results -o allure-report --clean
#  allure open allure-report