from selenium.webdriver.common.by import By
from tests.base_classes.test_base_methods import TestAppiumBase

class TestSettingsPage(TestAppiumBase):
    #locators
    apple_account_button: tuple = (By.ID, 'com.apple.settings.primaryAppleAccount')
    sign_in_manually_button: tuple = (By.ID, 'AUTH_MANUAL_SIGN_IN_CELL')
    email_phone_text_field: tuple = (By.ID, 'username-field')
    keypad_continue: tuple = (By.ID, 'continue')

    def __init__(self, driver):
        super().__init__(driver)

    ## Can use these page object methods OR use base methods with above locators parameters
    def test_click_apple_account_button(self):
        super().test_tap(self.apple_account_button, 'Apple Account')

