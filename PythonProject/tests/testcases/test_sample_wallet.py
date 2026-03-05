import pytest
import time
import requests

from tests.page_objects.launch_page import TestLaunchPage
from tests.page_objects.settings_page import TestSettingsPage


class TestWalletSample:

    @pytest.mark.smoketest
    def test_sample_with_conf(self, appium_driver):
        settings_page = TestSettingsPage(appium_driver)
        launch_page = TestLaunchPage(appium_driver)
        #launch_page.test_click_get_button()
        # OR
        #launch_page.test_tap(launch_page.get_button, 'Get')
        
        settings_page.test_tap(settings_page.apple_account_button, 'Apple Account')
        time.sleep(5)

    def test_request(self):
        x = requests.get("https://mercury.ase.apple.com/journey/10021/journeys/8846/versions/36101")
        print(x.status_code)
        print(x.content)







