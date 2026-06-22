import os
from dotenv import load_dotenv

load_dotenv()

# Application URL
BASE_URL = os.getenv('BASE_URL', 'http://localhost:5173')
API_URL = os.getenv('API_URL', 'http://localhost:5000')

# Browser Settings
BROWSER = os.getenv('BROWSER', 'chrome')
HEADLESS = os.getenv('HEADLESS', 'False').lower() == 'true'
WAIT_TIME = int(os.getenv('WAIT_TIME', '10'))
IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', '5'))

# Test Data
TEST_USER_ADMIN = {
    'email': os.getenv('ADMIN_EMAIL', 'admin@test.com'),
    'password': os.getenv('ADMIN_PASSWORD', 'AdminPassword123'),
}

TEST_USER_STAFF = {
    'email': os.getenv('STAFF_EMAIL', 'staff@test.com'),
    'password': os.getenv('STAFF_PASSWORD', 'StaffPassword123'),
}

TEST_CUSTOMER = {
    'name': 'Nguyễn Văn A',
    'email': 'customer@test.com',
    'phone': '0123456789',
    'address': '123 Nguyễn Huệ, TP HCM',
}

# Test Service
TEST_SERVICE = {
    'name': 'Vệ sinh nhà ở',
    'price': 200000,
}

# Log Settings
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
SCREENSHOT_ON_FAILURE = os.getenv('SCREENSHOT_ON_FAILURE', 'True').lower() == 'true'
