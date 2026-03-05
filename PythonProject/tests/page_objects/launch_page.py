from selenium.webdriver.common.by import By

from tests.base_classes.test_base_methods import TestAppiumBase

class TestLaunchPage(TestAppiumBase):
    #locators
    get_button: tuple = (By.XPATH, '(//XCUIElementTypeButton[@name="primary"])[2]')

    def __init__(self, driver):
        super().__init__(driver)

    ## Can use these page object methods OR use base methods with above locators parameters
    def test_click_get_button(self):
        super().test_tap(self.get_button, 'Get button')
