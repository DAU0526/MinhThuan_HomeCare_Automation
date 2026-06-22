from selenium.webdriver.common.by import By
from pages.BasePage import BasePage


class HomePage(BasePage):
    """Home Page Object Model"""

    # Locators
    HEADER_LOGO = (By.XPATH, "//header//img[@alt='Logo'] | //header//a[contains(text(), 'BTaskee')]")
    NAV_HOME = (By.LINK_TEXT, "Trang chủ")
    NAV_SERVICES = (By.LINK_TEXT, "Dịch vụ")
    NAV_CONTACT = (By.LINK_TEXT, "Liên hệ")
    NAV_ABOUT = (By.LINK_TEXT, "Về chúng tôi")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Đăng nhập')] | //a[contains(text(), 'Đăng nhập')]")
    REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Đăng ký')] | //a[contains(text(), 'Đăng ký')]")
    BOOKING_BUTTON = (By.XPATH, "//button[contains(text(), 'Đặt lịch')] | //a[contains(text(), 'Đặt lịch')]")
    
    # Welcome section
    WELCOME_TITLE = (By.XPATH, "//h1 | //h2[contains(text(), 'Chào mừng')]")
    WELCOME_SUBTITLE = (By.XPATH, "//p[contains(@class, 'subtitle')] | //p[contains(text(), 'dịch vụ')]")
    
    # Services section
    SERVICES_SECTION = (By.XPATH, "//section[contains(@class, 'services')] | //div[contains(@class, 'services')]")
    SERVICE_CARDS = (By.XPATH, "//div[contains(@class, 'service-card')] | //div[contains(@class, 'card')]")
    SERVICE_NAME = (By.XPATH, ".//h3 | .//h4")
    SERVICE_PRICE = (By.XPATH, ".//span[contains(@class, 'price')] | .//p[contains(text(), 'đ')]")
    
    # Footer
    FOOTER = (By.TAG_NAME, "footer")
    FOOTER_TEXT = (By.XPATH, "//footer//p | //footer//span")

    def __init__(self, driver):
        super().__init__(driver)
        self.page_url = "http://localhost:5173"

    def navigate_to_home(self):
        """Navigate to home page"""
        self.navigate_to(self.page_url)

    def is_home_page_loaded(self):
        """Check if home page is loaded"""
        return self.is_element_visible(self.WELCOME_TITLE)

    def click_login_button(self):
        """Click login button"""
        self.click(self.LOGIN_BUTTON)

    def click_register_button(self):
        """Click register button"""
        self.click(self.REGISTER_BUTTON)

    def click_booking_button(self):
        """Click booking button"""
        self.click(self.BOOKING_BUTTON)

    def click_navigation_link(self, link_name):
        """Click navigation link by text"""
        locator = (By.XPATH, f"//nav//a[contains(text(), '{link_name}')] | //nav//button[contains(text(), '{link_name}')]")
        self.click(locator)

    def get_welcome_title(self):
        """Get welcome title text"""
        return self.get_text(self.WELCOME_TITLE)

    def get_services_count(self):
        """Get number of services displayed"""
        elements = self.find_elements(self.SERVICE_CARDS)
        return len(elements)

    def get_service_details(self, index=0):
        """Get service details by index"""
        services = self.find_elements(self.SERVICE_CARDS)
        if index < len(services):
            service = services[index]
            name = service.find_element(*self.SERVICE_NAME).text if self.SERVICE_NAME else "N/A"
            return {'name': name}
        return None

    def is_footer_visible(self):
        """Check if footer is visible"""
        return self.is_element_visible(self.FOOTER)

    def scroll_to_footer(self):
        """Scroll to footer"""
        self.scroll_to_element(self.FOOTER)

    def get_header_logo(self):
        """Get header logo"""
        return self.find_element(self.HEADER_LOGO)

    def is_header_logo_displayed(self):
        """Check if header logo is displayed"""
        return self.is_element_visible(self.HEADER_LOGO)
