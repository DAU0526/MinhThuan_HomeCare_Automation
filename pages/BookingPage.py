from selenium.webdriver.common.by import By
from pages.BasePage import BasePage
import time


class BookingPage(BasePage):
    """Booking Page Object Model"""

    # Locators
    PAGE_TITLE = (By.XPATH, "//h1[contains(text(), 'Đặt')] | //h2[contains(text(), 'Booking')]")
    SERVICE_SELECT = (By.XPATH, "//select[@name='service'] | //div[contains(@class, 'service-select')]")
    SERVICE_OPTIONS = (By.XPATH, "//select[@name='service']//option | //div[contains(@class, 'service-option')]")
    
    DATE_INPUT = (By.XPATH, "//input[@type='date'] | //input[@name='date']")
    TIME_INPUT = (By.XPATH, "//input[@type='time'] | //input[@name='time']")
    
    PROVINCE_SELECT = (By.XPATH, "//select[@name='province'] | //div[contains(@class, 'province')]")
    DISTRICT_SELECT = (By.XPATH, "//select[@name='district'] | //div[contains(@class, 'district')]")
    WARD_SELECT = (By.XPATH, "//select[@name='ward'] | //div[contains(@class, 'ward')]")
    ADDRESS_INPUT = (By.XPATH, "//textarea[@name='address'] | //input[@name='detailAddress']")
    
    PHONE_INPUT = (By.XPATH, "//input[@name='phone'] | //input[@type='tel']")
    EMAIL_INPUT = (By.XPATH, "//input[@name='email'] | //input[@type='email']")
    
    PRICING_TYPE = (By.XPATH, "//select[@name='pricingType'] | //div[contains(@class, 'pricing')]")
    NOTES_TEXTAREA = (By.XPATH, "//textarea[@name='notes'] | //textarea[contains(@placeholder, 'ghi chú')]")
    
    SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Đặt lịch')] | //button[contains(text(), 'Book')]")
    CANCEL_BUTTON = (By.XPATH, "//button[contains(text(), 'Hủy')] | //button[contains(text(), 'Cancel')]")
    
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class, 'success')] | //span[contains(text(), 'thành công')]")
    ERROR_MESSAGE = (By.XPATH, "//div[contains(@class, 'error')] | //span[contains(@class, 'error')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.page_url = "http://localhost:5173/booking"

    def navigate_to_booking(self):
        """Navigate to booking page"""
        self.navigate_to(self.page_url)

    def is_booking_page_loaded(self):
        """Check if booking page is loaded"""
        return self.is_element_visible(self.PAGE_TITLE)

    def select_service(self, service_name):
        """Select service from dropdown"""
        service_select = self.find_element(self.SERVICE_SELECT)
        service_select.click()
        time.sleep(0.5)
        option = (By.XPATH, f"//option[contains(text(), '{service_name}')] | //div[contains(text(), '{service_name}')]")
        self.click(option)

    def enter_date(self, date_value):
        """Enter booking date"""
        self.input_text(self.DATE_INPUT, date_value)

    def enter_time(self, time_value):
        """Enter booking time"""
        self.input_text(self.TIME_INPUT, time_value)

    def select_province(self, province_name):
        """Select province"""
        province_select = self.find_element(self.PROVINCE_SELECT)
        province_select.click()
        time.sleep(0.5)
        option = (By.XPATH, f"//option[contains(text(), '{province_name}')] | //div[contains(text(), '{province_name}')]")
        self.click(option)

    def select_district(self, district_name):
        """Select district"""
        district_select = self.find_element(self.DISTRICT_SELECT)
        district_select.click()
        time.sleep(0.5)
        option = (By.XPATH, f"//option[contains(text(), '{district_name}')] | //div[contains(text(), '{district_name}')]")
        self.click(option)

    def select_ward(self, ward_name):
        """Select ward"""
        ward_select = self.find_element(self.WARD_SELECT)
        ward_select.click()
        time.sleep(0.5)
        option = (By.XPATH, f"//option[contains(text(), '{ward_name}')] | //div[contains(text(), '{ward_name}')]")
        self.click(option)

    def enter_address(self, address):
        """Enter detailed address"""
        self.input_text(self.ADDRESS_INPUT, address)

    def enter_phone(self, phone):
        """Enter phone number"""
        self.input_text(self.PHONE_INPUT, phone)

    def enter_email(self, email):
        """Enter email"""
        self.input_text(self.EMAIL_INPUT, email)

    def select_pricing_type(self, pricing_type):
        """Select pricing type (Theo giờ or Trọn gói)"""
        pricing_select = self.find_element(self.PRICING_TYPE)
        pricing_select.click()
        time.sleep(0.5)
        option = (By.XPATH, f"//option[contains(text(), '{pricing_type}')] | //div[contains(text(), '{pricing_type}')]")
        self.click(option)

    def enter_notes(self, notes):
        """Enter booking notes"""
        self.input_text(self.NOTES_TEXTAREA, notes)

    def click_submit_booking(self):
        """Click submit booking button"""
        self.click(self.SUBMIT_BUTTON)

    def click_cancel(self):
        """Click cancel button"""
        self.click(self.CANCEL_BUTTON)

    def fill_booking_form(self, booking_data):
        """Fill complete booking form"""
        if 'service' in booking_data:
            self.select_service(booking_data['service'])
        if 'date' in booking_data:
            self.enter_date(booking_data['date'])
        if 'time' in booking_data:
            self.enter_time(booking_data['time'])
        if 'province' in booking_data:
            self.select_province(booking_data['province'])
        if 'district' in booking_data:
            self.select_district(booking_data['district'])
        if 'ward' in booking_data:
            self.select_ward(booking_data['ward'])
        if 'address' in booking_data:
            self.enter_address(booking_data['address'])
        if 'phone' in booking_data:
            self.enter_phone(booking_data['phone'])
        if 'email' in booking_data:
            self.enter_email(booking_data['email'])
        if 'pricingType' in booking_data:
            self.select_pricing_type(booking_data['pricingType'])
        if 'notes' in booking_data:
            self.enter_notes(booking_data['notes'])

    def submit_booking(self, booking_data):
        """Fill and submit booking"""
        self.fill_booking_form(booking_data)
        self.click_submit_booking()

    def is_booking_successful(self):
        """Check if booking is successful"""
        return self.is_element_visible(self.SUCCESS_MESSAGE, timeout=5)

    def get_success_message(self):
        """Get success message"""
        if self.is_element_visible(self.SUCCESS_MESSAGE):
            return self.get_text(self.SUCCESS_MESSAGE)
        return ""

    def get_error_message(self):
        """Get error message"""
        if self.is_element_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return ""
