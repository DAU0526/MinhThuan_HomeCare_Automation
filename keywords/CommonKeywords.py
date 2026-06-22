from robot.api.deco import keyword
from robot.libraries.BuiltIn import BuiltIn
from pages.HomePage import HomePage
from pages.LoginPage import LoginPage
from pages.BookingPage import BookingPage
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from config.settings import BASE_URL, BROWSER, HEADLESS, WAIT_TIME, IMPLICIT_WAIT
import time


class CommonKeywords:
    """Common keywords for all tests"""

    ROBOT_LIBRARY_SCOPE = 'GLOBAL'

    def __init__(self):
        self.driver = None
        self.home_page = None
        self.login_page = None
        self.booking_page = None
        self.builtin = BuiltIn()

    @keyword
    def open_browser(self, browser_type=BROWSER, headless=HEADLESS):
        """Open browser and navigate to application"""
        options = Options()
        
        if headless:
            options.add_argument('--headless')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-extensions')
        options.add_argument('--disable-popup-blocking')
        
        import os
        driver_path = ChromeDriverManager().install()
        driver_path = os.path.normpath(driver_path)
        service = Service(driver_path)
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.set_page_load_timeout(WAIT_TIME)
        self.driver.implicitly_wait(IMPLICIT_WAIT)
        
        # Initialize page objects
        self.home_page = HomePage(self.driver)
        self.login_page = LoginPage(self.driver)
        self.booking_page = BookingPage(self.driver)
        
        return self.driver

    @keyword
    def close_browser(self):
        """Close browser"""
        if self.driver:
            self.driver.quit()

    @keyword
    def navigate_to_home(self):
        """Navigate to home page"""
        self.home_page.navigate_to_home()

    @keyword
    def navigate_to_login(self):
        """Navigate to login page"""
        self.login_page.navigate_to_login()

    @keyword
    def navigate_to_booking(self):
        """Navigate to booking page"""
        self.booking_page.navigate_to_booking()

    @keyword
    def home_page_should_be_loaded(self):
        """Verify home page is loaded"""
        assert self.home_page.is_home_page_loaded(), "Home page is not loaded"

    @keyword
    def login_page_should_be_loaded(self):
        """Verify login page is loaded"""
        assert self.login_page.is_login_page_loaded(), "Login page is not loaded"

    @keyword
    def booking_page_should_be_loaded(self):
        """Verify booking page is loaded"""
        assert self.booking_page.is_booking_page_loaded(), "Booking page is not loaded"

    @keyword
    def login_with_credentials(self, email, password):
        """Login with email and password"""
        self.login_page.login(email, password)
        time.sleep(2)  # Wait for page redirect

    @keyword
    def create_booking(self, service, date_val, time_val, province, district, ward, address, phone, email):
        """Create a new booking"""
        booking_data = {
            'service': service,
            'date': date_val,
            'time': time_val,
            'province': province,
            'district': district,
            'ward': ward,
            'address': address,
            'phone': phone,
            'email': email,
        }
        self.booking_page.submit_booking(booking_data)
        time.sleep(2)  # Wait for submission

    @keyword
    def booking_should_be_successful(self):
        """Verify booking is successful"""
        assert self.booking_page.is_booking_successful(), "Booking was not successful"

    @keyword
    def take_screenshot_on_failure(self, test_name):
        """Take screenshot on test failure"""
        screenshot_path = self.home_page.take_screenshot(f"{test_name}_failure.png")
        self.builtin.log(f"Screenshot saved: {screenshot_path}")

    @keyword
    def wait_for_page_load(self):
        """Wait for page to load"""
        self.home_page.wait_for_page_load()

    @keyword
    def get_error_message(self):
        """Get error message from page"""
        return self.login_page.get_error_message()

    @keyword
    def get_current_url(self):
        """Get current URL"""
        return self.driver.current_url

    @keyword
    def page_title_should_be(self, title):
        """Verify page title"""
        actual_title = self.home_page.get_page_title()
        assert title in actual_title, f"Expected title '{title}' not found in '{actual_title}'"

    @keyword
    def element_should_be_visible(self, locator_string):
        """Check if element is visible"""
        # Convert string locator to tuple
        parts = locator_string.split(":")
        if len(parts) == 2:
            locator = (parts[0], parts[1])
        else:
            raise ValueError(f"Invalid locator format: {locator_string}")
        
        return self.home_page.is_element_visible(locator)

    @keyword
    def element_should_not_be_visible(self, locator_string):
        """Check if element is not visible"""
        result = self.element_should_be_visible(locator_string)
        assert not result, f"Element should not be visible"

    @keyword
    def scroll_to_bottom(self):
        """Scroll to bottom of page"""
        self.home_page.scroll_to_bottom()

    @keyword
    def scroll_to_top(self):
        """Scroll to top of page"""
        self.home_page.scroll_to_top()

    @keyword
    def wait_for_seconds(self, seconds):
        """Wait for specified seconds"""
        time.sleep(float(seconds))

