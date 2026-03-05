from appium.webdriver.appium_service import AppiumService
from appium import webdriver
from appium.options.ios import XCUITestOptions
from appium.webdriver.common.appiumby import AppiumBy
import pytest
from selenium.webdriver.common.service import Service
from webdriver_manager.chrome import ChromeDriverManager

## IF NEEDED

@pytest.fixture(params=["chrome", "safari"])
def selenium_driver(request):
    browser = request.param
    print(f"Creating {browser} driver")
    if browser == "chrome":
        web_driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    elif browser == "safari":
        web_driver = webdriver.Safari
    else:
        raise TypeError(f"Expected safari(default) browser or chrome driver, but resulted to {browser}")
    yield web_driver
    print(f"Quitting {browser} driver")
    web_driver.quit()

def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="safari", help="browser will execute safari by default"
    )
# Device Capabilities for Simulator - iPhone 16, version 18.1
_capabilities = dict(
    deviceName = 'iPhone_16_18.1',
    platformName = 'iOS',
    automationName = 'XCUITest',
    platformVersion = '18.1',
    udid = '12D3EDF5-4710-41BF-BEF4-DC06AD317D1B',
    bundleId = 'com.apple.Passbook',
    autoDismissAlerts = 'true',
    printPageOnFindFailure = 'true'
)

_appium_server_url = 'http://localhost:4723'

class TestWalletSample:

    @pytest.fixture()
    def driver(self) -> None:
        #start server
        appium_service = AppiumService()
        if not appium_service.is_running:
            print(f"----Starting Appium server----")
            appium_service.start()
        else:
            print(f"----Appium server was already running!----")

        self.driver = webdriver.Remote(_appium_server_url, options=XCUITestOptions().load_capabilities(_capabilities))

        if appium_service.is_running:
            print(f"----Stopping Appium server----")
            appium_service.stop()
        else:
            print(f"----Appium server has never ran----")

        self.driver.find_element(by=AppiumBy.XPATH, value='(//XCUIElementTypeButton[@name="primary"])[2]').click()

