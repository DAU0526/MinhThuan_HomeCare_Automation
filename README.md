# QA Automation Test Framework

Comprehensive automation testing framework for BTaskee Web Application using Robot Framework, Selenium, and Page Object Model (POM) pattern.

## 📁 Cấu Trúc Thư Mục

```
qa-automation/
├── pages/                    # Page Object Model files
│   ├── BasePage.py          # Base page class with common methods
│   ├── HomePage.py          # Home page objects
│   ├── LoginPage.py         # Login page objects
│   └── BookingPage.py       # Booking page objects
├── tests/                    # Robot Framework test files
│   ├── 01_HomePage.robot    # Home page tests
│   ├── 02_LoginPage.robot   # Login page tests
│   ├── 03_BookingPage.robot # Booking page tests
│   └── 04_IntegrationTests.robot  # API integration tests
├── keywords/                 # Custom Robot Framework keywords
│   └── CommonKeywords.py    # Common keywords for all tests
├── resources/               # Test resources
│   └── test_data.py        # Test data and constants
├── config/                  # Configuration files
│   ├── settings.py         # Application settings
│   └── .env                # Environment variables
├── results/                # Test results (auto-generated)
├── screenshots/            # Screenshots on failure (auto-generated)
├── requirements.txt        # Python dependencies
├── run_tests.sh           # Test runner script (Linux/Mac)
├── run_tests.bat          # Test runner script (Windows)
└── README.md              # This file
```

## 🚀 Cài Đặt

### 1. Yêu Cầu Hệ Thống
- Python 3.8+
- pip (Python package manager)
- Chrome/Chromium browser
- Node.js (for running the application)

### 2. Cài Đặt Depencies

```bash
# Navigate to qa-automation folder
cd qa-automation

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Cấu Hình Environment

Chỉnh sửa file `.env` với thông tin của bạn:

```env
BASE_URL=http://localhost:5173
API_URL=http://localhost:5000
BROWSER=chrome
HEADLESS=False
WAIT_TIME=10
IMPLICIT_WAIT=5
```

## 📝 Cấu Trúc Test

### Page Object Model (POM)

Mỗi trang web được đại diện bởi một class chứa:
- **Locators**: Các định danh phần tử (XPath, CSS, ID, v.v.)
- **Methods**: Các hành động trên trang (click, input text, v.v.)

#### Ví dụ - LoginPage.py:
```python
class LoginPage(BasePage):
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Đăng nhập')]")
    
    def login(self, email, password):
        self.input_text(self.EMAIL_INPUT, email)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
```

### Custom Keywords (Robot Framework)

File `keywords/CommonKeywords.py` cung cấp các keyword tái sử dụng cho Robot Framework:

```robot
*** Test Cases ***
User Can Login
    Open Browser
    Navigate To Login
    Login With Credentials    admin@test.com    Admin@123
    Close Browser
```

## 🧪 Chạy Tests

### Chạy tất cả tests:

**Windows:**
```bash
run_tests.bat
```

**Linux/Mac:**
```bash
bash run_tests.sh
```

### Chạy tests cụ thể:

```bash
# Run tests từ file cụ thể
robot tests/02_LoginPage.robot

# Run tests với tag cụ thể
robot --include smoke tests/

# Run tests loại trừ tag nào đó
robot --exclude negative tests/

# Run với parallelization
pabot --processes 4 tests/

# Run với output chi tiết
robot --verbosity TRACE tests/
```

### Tùy chọn chạy:

```bash
# Headless mode (không hiển thị browser)
robot --variable HEADLESS:True tests/

# Custom wait time
robot --variable WAIT_TIME:15 tests/

# Output directory
robot --outputdir ./results tests/

# Screenshots on failure
robot --screenshots on_failure tests/
```

## 📊 Xem Kết Quả

Sau khi chạy tests, kết quả sẽ được lưu trong thư mục `results/`:

- **log.html**: Đăng nhập chi tiết của test run
- **report.html**: Báo cáo tóm tắt
- **output.xml**: Dữ liệu thô

Mở `log.html` trong browser để xem chi tiết:
```bash
# Windows
start results/log.html

# Linux/Mac
open results/log.html
```

## 📚 Viết Test Mới

### 1. Tạo Page Object

**pages/NewPage.py:**
```python
from selenium.webdriver.common.by import By
from pages.BasePage import BasePage

class NewPage(BasePage):
    # Define locators
    ELEMENT = (By.XPATH, "//locator")
    
    # Define methods
    def interact_with_element(self):
        self.click(self.ELEMENT)
```

### 2. Thêm Keyword (nếu cần)

**keywords/CommonKeywords.py:**
```python
@keyword
def interact_with_new_page(self):
    """Keyword to interact with new page"""
    # Implementation
```

### 3. Tạo Test File

**tests/05_NewPage.robot:**
```robot
*** Settings ***
Library    ../keywords/CommonKeywords.py

*** Test Cases ***
New Page Test
    [Tags]    smoke
    Navigate To New Page
    Interact With New Page
```

## 🔧 Troubleshooting

### Các vấn đề thường gặp:

#### 1. ChromeDriver version mismatch
```bash
# Update webdriver-manager
pip install --upgrade webdriver-manager
```

#### 2. Element not found
- Kiểm tra locator có chính xác không
- Đảm bảo element đã load (implicitly wait)
- Sử dụng `wait_for_element_visible()`

#### 3. Tests timeout
```bash
# Tăng timeout
robot --variable WAIT_TIME:30 tests/
```

#### 4. Port 5173 not accessible
- Đảm bảo frontend đang chạy: `npm start` trong thư mục client
- Kiểm tra BASE_URL trong `.env`

## 🎯 Best Practices

### 1. Test Organization
- Tổ chức tests theo tính năng (HomePage, LoginPage, v.v.)
- Sử dụng tags để phân loại (smoke, regression, negative, v.v.)

### 2. Locators
- Ưu tiên ID hoặc Name
- Sử dụng XPath khi cần thiết
- Tránh locators phức tạp (dễ bị break)

### 3. Wait Strategies
- Sử dụng explicit wait (preferred)
- Tránh hardcode sleep (sử dụng khi cần thiết)
- Cấu hình implicit wait cho fallback

### 4. Test Data
- Sử dụng file test_data.py
- Tránh hardcode data
- Sử dụng fixtures cho data setup

### 5. Error Handling
- Capture screenshots on failure
- Log chi tiết
- Sử dụng assertion messages rõ ràng

## 📊 Test Coverage

Hiện tại framework bao gồm tests cho:

- ✅ **Home Page**: Navigation, UI elements
- ✅ **Login Page**: Authentication flows
- ✅ **Booking Page**: Booking form operations  
- ✅ **Integration**: API connectivity

Các test còn thiếu có thể được thêm vào dễ dàng.

## 🔒 Security

- Không commit `.env` file với credentials thật
- Sử dụng environment variables cho sensitive data
- Đổi test credentials thường xuyên

## 📝 Logging

Framework tự động logging chi tiết:
- Test execution flow
- Keyword calls
- Element interactions
- Errors and exceptions

Xem logs trong `results/log.html`

## 🤝 Contributing

Khi thêm tests mới:
1. Follow POM pattern
2. Thêm meaningful docstrings
3. Sử dụng proper naming conventions
4. Commit tests cùng với page objects

## 📞 Support

Để debug tests:
```bash
# Run với verbose logging
robot --verbosity TRACE tests/

# Run một test cụ thể
robot tests/02_LoginPage.robot::User Can Login

# Enable debug output
robot --variable BROWSER:chrome-debug tests/
```

## 📜 License

Automation framework for BTaskee project - 2026

---

**Last Updated**: June 2026
**Framework Version**: 1.0
**Compatibility**: Robot Framework 7.0+, Selenium 4.15+
