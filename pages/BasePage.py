from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time
import os
from datetime import datetime


class BasePage:
    """Base Page class with common methods for all pages"""

    def __init__(self, driver, wait_time=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, wait_time)
        self.actions = ActionChains(driver)
        self.wait_time = wait_time

    # Wait Methods
    def wait_for_element(self, locator, timeout=None):
        """Wait for element to be present"""
        if timeout is None:
            timeout = self.wait_time
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def wait_for_element_visible(self, locator, timeout=None):
        """Wait for element to be visible"""
        if timeout is None:
            timeout = self.wait_time
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_element_clickable(self, locator, timeout=None):
        """Wait for element to be clickable"""
        if timeout is None:
            timeout = self.wait_time
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    # Finding Elements
    def find_element(self, locator):
        """Find single element"""
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        """Find multiple elements"""
        return self.driver.find_elements(*locator)

    # Actions
    def click(self, locator):
        """Click on element"""
        element = self.wait_for_element_clickable(locator)
        element.click()

    def input_text(self, locator, text):
        """Input text into element"""
        element = self.wait_for_element_visible(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        """Get text from element"""
        element = self.wait_for_element_visible(locator)
        return element.text

    def is_element_visible(self, locator, timeout=5):
        """Check if element is visible"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except:
            return False

    def is_element_present(self, locator, timeout=5):
        """Check if element is present"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except:
            return False

    def wait_for_page_load(self):
        """Wait for page to be fully loaded"""
        self.wait.until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )

    def get_page_title(self):
        """Get page title"""
        return self.driver.title

    def get_current_url(self):
        """Get current URL"""
        return self.driver.current_url

    def navigate_to(self, url):
        """Navigate to URL"""
        self.driver.get(url)
        self.wait_for_page_load()

    def refresh_page(self):
        """Refresh page"""
        self.driver.refresh()
        self.wait_for_page_load()

    def go_back(self):
        """Go back in browser"""
        self.driver.back()
        self.wait_for_page_load()

    def go_forward(self):
        """Go forward in browser"""
        self.driver.forward()
        self.wait_for_page_load()

    def scroll_to_element(self, locator):
        """Scroll to element"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        time.sleep(0.5)

    def scroll_to_bottom(self):
        """Scroll to bottom of page"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def scroll_to_top(self):
        """Scroll to top of page"""
        self.driver.execute_script("window.scrollTo(0, 0);")

    def get_element_attribute(self, locator, attribute):
        """Get attribute value of element"""
        element = self.find_element(locator)
        return element.get_attribute(attribute)

    def hover_element(self, locator):
        """Hover over element"""
        element = self.find_element(locator)
        self.actions.move_to_element(element).perform()

    def double_click(self, locator):
        """Double click element"""
        element = self.find_element(locator)
        self.actions.double_click(element).perform()

    def right_click(self, locator):
        """Right click element"""
        element = self.find_element(locator)
        self.actions.context_click(element).perform()

    def drag_and_drop(self, source_locator, target_locator):
        """Drag and drop element"""
        source = self.find_element(source_locator)
        target = self.find_element(target_locator)
        self.actions.drag_and_drop(source, target).perform()

    def take_screenshot(self, filename=None):
        """Take screenshot"""
        if filename is None:
            filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        
        filepath = os.path.join('screenshots', filename)
        os.makedirs('screenshots', exist_ok=True)
        self.driver.save_screenshot(filepath)
        return filepath

    def switch_to_frame(self, locator):
        """Switch to frame"""
        frame = self.find_element(locator)
        self.driver.switch_to.frame(frame)

    def switch_to_default_content(self):
        """Switch to default content"""
        self.driver.switch_to.default_content()

    def switch_to_alert(self):
        """Switch to alert"""
        return self.driver.switch_to.alert

    def accept_alert(self):
        """Accept alert"""
        self.switch_to_alert().accept()

    def dismiss_alert(self):
        """Dismiss alert"""
        self.switch_to_alert().dismiss()

    def get_alert_text(self):
        """Get alert text"""
        return self.switch_to_alert().text

    def send_keys(self, locator, *keys):
        """Send keys to element"""
        element = self.find_element(locator)
        element.send_keys(*keys)

    def press_enter(self, locator):
        """Press Enter key"""
        self.send_keys(locator, Keys.ENTER)

    def press_escape(self, locator=None):
        """Press Escape key"""
        if locator:
            self.send_keys(locator, Keys.ESCAPE)
        else:
            self.driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ESCAPE)

    def clear_field(self, locator):
        """Clear input field"""
        element = self.find_element(locator)
        element.clear()

    def switch_to_new_window(self):
        """Switch to new window"""
        self.driver.switch_to.window(self.driver.window_handles[-1])

    def close_window(self):
        """Close current window"""
        self.driver.close()

    def get_window_count(self):
        """Get number of open windows"""
        return len(self.driver.window_handles)
