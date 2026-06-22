from selenium.webdriver.common.by import By
from pages.BasePage import BasePage


class LoginPage(BasePage):
    """Login Page Object Model"""

    # Locators
    PAGE_TITLE = (By.XPATH, "//h1[contains(text(), 'Đăng nhập')] | //h2[contains(text(), 'Login')]")
    EMAIL_INPUT = (By.NAME, "email") or (By.ID, "email") or (By.XPATH, "//input[@type='email']")
    PASSWORD_INPUT = (By.NAME, "password") or (By.ID, "password") or (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Đăng nhập')] | //button[contains(text(), 'Login')]")
    REGISTER_LINK = (By.XPATH, "//a[contains(text(), 'Đăng ký')] | //a[contains(text(), 'Register')]")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Quên mật khẩu')]")
    
    # Error/Success messages
    ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error')] | //span[contains(@class, 'error')]")
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success')] | //span[contains(@class, 'success')]")
    EMAIL_ERROR = (By.XPATH, "//input[@name='email']/following-sibling::span[contains(@class, 'error')]")
    PASSWORD_ERROR = (By.XPATH, "//input[@name='password']/following-sibling::span[contains(@class, 'error')]")
    
    # Loading indicator
    LOADING_SPINNER = (By.XPATH, "//div[contains(@class, 'spinner')] | //div[contains(@class, 'loader')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.page_url = "http://localhost:5173/admin-dashboard"

    def navigate_to_login(self):
        """Navigate to login page"""
        self.navigate_to(self.page_url)

    def is_login_page_loaded(self):
        """Check if login page is loaded"""
        return self.is_element_visible(self.PAGE_TITLE)

    def enter_email(self, email):
        """Enter email address"""
        self.input_text(self.EMAIL_INPUT, email)

    def enter_password(self, password):
        """Enter password"""
        self.input_text(self.PASSWORD_INPUT, password)

    def click_login(self):
        """Click login button"""
        self.click(self.LOGIN_BUTTON)

    def login(self, email, password):
        """Complete login flow"""
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    def click_register_link(self):
        """Click register link"""
        self.click(self.REGISTER_LINK)

    def click_forgot_password(self):
        """Click forgot password link"""
        self.click(self.FORGOT_PASSWORD_LINK)

    def get_error_message(self):
        """Get error message"""
        if self.is_element_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return ""

    def get_email_error(self):
        """Get email field error"""
        if self.is_element_visible(self.EMAIL_ERROR):
            return self.get_text(self.EMAIL_ERROR)
        return ""

    def get_password_error(self):
        """Get password field error"""
        if self.is_element_visible(self.PASSWORD_ERROR):
            return self.get_text(self.PASSWORD_ERROR)
        return ""

    def is_login_button_enabled(self):
        """Check if login button is enabled"""
        button = self.find_element(self.LOGIN_BUTTON)
        return button.is_enabled()

    def is_loading(self):
        """Check if page is loading"""
        return self.is_element_visible(self.LOADING_SPINNER, timeout=2)

    def wait_for_loading_to_complete(self):
        """Wait for loading to complete"""
        try:
            self.wait_for_element_visible(self.LOADING_SPINNER)
            while self.is_element_visible(self.LOADING_SPINNER, timeout=2):
                pass
        except:
            pass
