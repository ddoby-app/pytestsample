from appium.webdriver.appium_service import AppiumService
from appium import webdriver
from appium.options.ios import XCUITestOptions
import pytest

##Device Capabilities for Simulator - iPhone 16, version 18.1
_caps = dict(
    deviceName = 'iPhone_16_18.1',
    platformName = 'iOS',
    automationName = 'XCUITest',
    platformVersion = '18.1',
    udid = '12D3EDF5-4710-41BF-BEF4-DC06AD317D1B',
    bundleId = 'com.apple.Preferences',
    autoDismissAlerts = 'true',
    noReset = 'false',
    showXcodeLog = 'true'
)

_appium_server_url = 'http://localhost:4723'

@pytest.fixture()
def appium_driver():

    #start server
    appium_service = AppiumService()
    if not appium_service.is_running:
        print(f"----Starting Appium server----")
        appium_service.start()
    else:
        print(f"----Appium server was already running!----")

    print(f"----Starting XCUITest Driver----")
    driver = webdriver.Remote(_appium_server_url, options=XCUITestOptions().load_capabilities(_caps))

    yield driver
    print(f"Quitting driver")
    driver.quit()

    if appium_service.is_running:
        print(f"----Stopping Appium server----")
        appium_service.stop()
    else:
        print(f"----Appium server has never ran----")