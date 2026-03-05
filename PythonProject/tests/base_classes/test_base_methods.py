from selenium.common import NoSuchElementException
from selenium.webdriver.remote.webelement import WebElement
from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from PIL import Image
import numpy as np


class TestAppiumBase:
    __test__ = False
    # constructor

    def __init__(self, driver: WebDriver):
        self._driver = driver

    def _find(self, locator: tuple) -> WebElement:
        return self._driver.find_element(*locator)

    def _wait_until_element_is_visible(self, locator, time = 10) :
        wait = WebDriverWait(self._driver, time)
        wait.until(ec.visibility_of_element_located(locator))

    # appium set up methods

    # color == "light" or "dark"
    def set_mobile_background_appearance(self, color: str):
        self._driver.execute_script(f"mobile: setAppearance", {f"style: {color}"})

    # appium driver execution methods

    def test_enter_text(self, locator: tuple, text_to_enter: str):
        self._wait_until_element_is_visible(locator)
        self._find(locator).send_keys(text_to_enter)

    def test_tap(self, locator: tuple, button_name):
        self._wait_until_element_is_visible(locator)
        self._find(locator).click()
        print(f'Tapping {button_name} button')

    # appium verification methods
    def verify_text(self, locator: tuple, text_to_be_verified):
        self._wait_until_element_is_visible(locator)
        element_text = self._find(locator).get_attribute('label')
        assert element_text, text_to_be_verified

    def verify_element_is_displayed(self, locator: tuple) -> bool:
        self._wait_until_element_is_visible(locator)
        try:
            return self._find(locator).is_displayed()
        except NoSuchElementException:
            return False

    def verify_element_is_selected(self, locator: tuple) -> bool:
        self._wait_until_element_is_visible(locator)
        try:
            return self._find(locator).is_selected()
        except NoSuchElementException:
            return False

    # image compare method, may need to adjust
    def compare_images(self, locator:tuple, image_file: str):
        self._wait_until_element_is_visible(locator)
        try:
            image_found = self._find(locator).screenshot('test.png')
            img_found = np.array(image_found)
            image_compared = Image.open(image_file)
            img_compared = np.array(image_compared)
            assert img_found, img_compared
        except FileNotFoundError:
            print("Unable to find this file")
