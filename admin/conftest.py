import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from dotenv import load_dotenv

load_dotenv()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture
def driver(request):
    options = Options()
    options.add_argument("--incognito")
    options.add_argument("--disable-notifications")
    options.add_argument("--deny-permission-prompts")
    options.add_argument("--disable-save-password-bubble")
    options.add_argument("--disable-infobars")
    options.add_argument("--no-first-run")
    options.add_argument("--no-default-browser-check")
    options.add_argument(
        "--disable-features=PasswordLeakDetection,PasswordCheck,"
        "SafetyCheck,LocalNetworkAccessChecks,LocalNetworkAccessChecksWebSockets,"
        "BlockInsecurePrivateNetworkRequests"
    )
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
            "profile.default_content_setting_values.notifications": 2,
            "profile.default_content_setting_values.geolocation": 2,
            "profile.default_content_setting_values.local_network_access": 2,
            "safebrowsing.enabled": False,
        },
    )

    browser = webdriver.Chrome(options=options)
    browser.maximize_window()

    yield browser

    report = getattr(request.node, "rep_call", None)
    if report is not None and report.failed:
        os.makedirs("screenshots", exist_ok=True)
        browser.save_screenshot(os.path.join("screenshots", request.node.name + ".png"))
        print("FAILED AT URL:", browser.current_url)
    browser.quit()
