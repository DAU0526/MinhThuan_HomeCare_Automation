# QA Automation Quick Start Guide

## ⚡ Khởi Động Nhanh

### 1. Chuẩn Bị Môi Trường

```bash
# Clone or navigate to project
cd qa-automation

# Install dependencies
pip install -r requirements.txt
```

### 2. Cấu Hình

Cập nhật file `.env`:
```env
BASE_URL=http://localhost:5173
API_URL=http://localhost:5000
ADMIN_EMAIL=your_admin_email@test.com
ADMIN_PASSWORD=your_admin_password
STAFF_EMAIL=your_staff_email@test.com
STAFF_PASSWORD=your_staff_password
```

### 3. Chạy Tests

**Chạy tất cả tests:**
```bash
# Windows
run_tests.bat

# Linux/Mac
bash run_tests.sh
```

**Chạy tests cụ thể:**
```bash
# Chạy chỉ smoke tests
robot --include smoke tests/

# Chạy chỉ home page tests
robot tests/01_HomePage.robot

# Chạy với parallelization
pabot --processes 4 tests/
```

### 4. Xem Kết Quả

Mở file `results/log.html` trong browser để xem chi tiết.

## 📋 Test Cases Hiện Có

### Home Page Tests (01_HomePage.robot)
- ✅ Verify home page loads
- ✅ Verify header logo displays
- ✅ Verify services section
- ✅ Verify footer visibility
- ✅ Navigation links

### Login Page Tests (02_LoginPage.robot)
- ✅ Login page loads
- ✅ Email input field
- ✅ Password input field
- ✅ Login button functionality
- ✅ Registration link
- ✅ Invalid credentials handling
- ✅ Valid login flow

### Booking Page Tests (03_BookingPage.robot)
- ✅ Booking page loads
- ✅ Form fields validation
- ✅ Service selection
- ✅ Date/time selection
- ✅ Location selection
- ✅ Form submission
- ✅ Success message verification
- ✅ Error handling
- ✅ Booking cancellation

### Integration Tests (04_IntegrationTests.robot)
- ✅ Backend API connectivity
- ✅ Services API response
- ✅ Booking API validation

## 🛠️ Cấu Trúc Thư Mục Chi Tiết

```
qa-automation/
├── pages/                           # Page Object Models
│   ├── BasePage.py                 # Base class với common methods
│   ├── HomePage.py                 # Home page elements & methods
│   ├── LoginPage.py                # Login page elements & methods
│   └── BookingPage.py              # Booking page elements & methods
│
├── tests/                          # Robot Framework test files
│   ├── 01_HomePage.robot           # Home page test suite
│   ├── 02_LoginPage.robot          # Login test suite
│   ├── 03_BookingPage.robot        # Booking test suite
│   └── 04_IntegrationTests.robot   # Integration test suite
│
├── keywords/                       # Custom Robot Framework keywords
│   └── CommonKeywords.py          # Reusable keywords
│
├── resources/                      # Test resources
│   └── test_data.py               # Test data constants
│
├── config/                         # Configuration files
│   ├── settings.py                # Application settings
│   ├── TestListener.py            # Custom listener
│   └── .env                       # Environment variables
│
├── results/                        # Test execution results (auto-generated)
├── screenshots/                    # Failure screenshots (auto-generated)
├── robot.ini                       # Robot Framework config
├── requirements.txt                # Python packages
├── run_tests.sh                    # Linux/Mac runner
├── run_tests.bat                   # Windows runner
├── QUICK_START.md                  # This file
└── README.md                       # Full documentation
```

## 🚀 Page Object Model (POM) Pattern

### Ví dụ - LoginPage.py:

```python
from selenium.webdriver.common.by import By
from pages.BasePage import BasePage

class LoginPage(BasePage):
    # Locators
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Đăng nhập')]")
    
    # Methods
    def login(self, email, password):
        """Complete login flow"""
        self.input_text(self.EMAIL_INPUT, email)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
```

### Ví dụ - Robot Framework test:

```robot
*** Settings ***
Library    ../keywords/CommonKeywords.py

*** Test Cases ***
User Can Login
    [Tags]    smoke    login
    Navigate To Login
    Login Page Should Be Loaded
    Login With Credentials    admin@test.com    Admin@123
    Wait For Seconds    2
```

## 🎯 Keyword Tham Chiếu

### Common Keywords:

| Keyword | Mô Tả |
|---------|-------|
| `Open Browser` | Mở browser và navigate tới app |
| `Close Browser` | Đóng browser |
| `Navigate To Home` | Đi tới home page |
| `Navigate To Login` | Đi tới login page |
| `Navigate To Booking` | Đi tới booking page |
| `Home Page Should Be Loaded` | Verify home page loaded |
| `Login Page Should Be Loaded` | Verify login page loaded |
| `Booking Page Should Be Loaded` | Verify booking page loaded |
| `Login With Credentials` | Thực hiện login |
| `Create Booking` | Tạo booking mới |
| `Booking Should Be Successful` | Verify booking success |

## 🔍 Debugging Tips

### Enable Verbose Output:
```bash
robot --verbosity TRACE tests/02_LoginPage.robot
```

### Run Single Test:
```bash
robot tests/02_LoginPage.robot::User Can Login
```

### Take Screenshots:
```bash
robot --screenshots on_failure tests/
```

### Custom Wait Time:
```bash
robot --variable WAIT_TIME:20 tests/
```

### Headless Mode:
```bash
robot --variable HEADLESS:True tests/
```

## ⚙️ Cấu Hình BasePage Methods

BasePage cung cấp nhiều utility methods:

```python
# Element actions
element = self.wait_for_element_visible(locator)  # Wait & find
self.click(locator)                               # Click element
self.input_text(locator, "text")                  # Type text
text = self.get_text(locator)                     # Get text
self.is_element_visible(locator)                  # Check visibility

# Navigation
self.navigate_to(url)                             # Navigate to URL
self.refresh_page()                               # Refresh
self.go_back()                                    # Browser back
self.go_forward()                                 # Browser forward

# Advanced actions
self.scroll_to_element(locator)                   # Scroll to element
self.hover_element(locator)                       # Hover
self.double_click(locator)                        # Double click
self.drag_and_drop(source, target)                # Drag & drop
self.take_screenshot("filename.png")              # Screenshot

# Wait methods
self.wait_for_element(locator)                    # Wait for presence
self.wait_for_element_visible(locator)            # Wait for visibility
self.wait_for_element_clickable(locator)          # Wait for clickable
```

## 📊 Test Results

Kết quả được lưu trong thư mục `results/`:

- **log.html** - Chi tiết test execution
- **report.html** - Báo cáo tóm tắt  
- **output.xml** - Raw data

Mở `log.html` để xem:
- ✅/❌ Test status
- ⏱️ Execution time
- 📸 Screenshots on failure
- 📝 Logs & details

## 🐛 Troubleshooting

### Problem: Element not found
```python
# Solution: Add explicit wait
element = self.wait_for_element_visible(locator, timeout=15)
```

### Problem: Timeout on page load
```bash
# Solution: Increase wait time
robot --variable WAIT_TIME:30 tests/
```

### Problem: Port 5173 not accessible
```bash
# Solution: Ensure frontend is running
npm start  # In client directory
```

### Problem: ChromeDriver version mismatch
```bash
# Solution: Update webdriver-manager
pip install --upgrade webdriver-manager
```

## 📚 Thêm Thông Tin

- Full docs: Xem [README.md](README.md)
- Robot Framework docs: https://robotframework.org
- Selenium docs: https://selenium.dev

---

**Bắt đầu ngay:** Chạy `run_tests.bat` (Windows) hoặc `bash run_tests.sh` (Linux/Mac) 🚀
