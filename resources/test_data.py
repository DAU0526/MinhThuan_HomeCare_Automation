"""Test data for automation tests"""

# Admin credentials
ADMIN_CREDENTIALS = {
    'email': 'admin@example.com',
    'password': 'Admin@123'
}

# Staff credentials
STAFF_CREDENTIALS = {
    'email': 'staff@example.com',
    'password': 'Staff@123'
}

# Customer credentials
CUSTOMER_CREDENTIALS = {
    'email': 'customer@example.com',
    'password': 'Customer@123'
}

# Invalid credentials
INVALID_CREDENTIALS = {
    'email': 'invalid@test.com',
    'password': 'InvalidPassword123'
}

# Test booking data
BOOKING_DATA_VALID = {
    'service': 'Vệ sinh nhà ở',
    'date': '2026-07-15',
    'time': '14:00',
    'province': 'Hồ Chí Minh',
    'district': 'Quận 1',
    'ward': 'Phường Bến Nghé',
    'address': '123 Nguyễn Huệ',
    'phone': '0912345678',
    'email': 'customer@test.com',
    'pricingType': 'Theo giờ',
    'notes': 'Vui lòng đến vào buổi sáng'
}

BOOKING_DATA_MINIMAL = {
    'service': 'Vệ sinh nhà ở',
    'date': '2026-07-15',
    'time': '14:00',
    'province': 'Hồ Chí Minh',
    'district': 'Quận 1',
    'ward': 'Phường Bến Nghé',
    'address': '123 Nguyễn Huệ',
    'phone': '0912345678',
    'email': 'customer@test.com'
}

# Test services
SERVICES = [
    'Vệ sinh nhà ở',
    'Sửa chữa điện nước',
    'Sơn sửa',
    'Thi công nội thất'
]

# Locations
PROVINCES = ['Hồ Chí Minh', 'Hà Nội', 'Đà Nẵng']

DISTRICTS_HCM = ['Quận 1', 'Quận 2', 'Quận 3', 'Quận 4', 'Quận 5']

WARDS_Q1 = ['Phường Bến Nghé', 'Phường Bến Thành', 'Phường Cầu Ông Lãnh']

# Error messages
ERROR_MESSAGES = {
    'invalid_email': 'Email không hợp lệ',
    'invalid_password': 'Mật khẩu không chính xác',
    'missing_field': 'Vui lòng điền tất cả các trường',
    'booking_failed': 'Đặt lịch không thành công'
}

# Success messages
SUCCESS_MESSAGES = {
    'login_success': 'Đăng nhập thành công',
    'booking_success': 'Đặt lịch thành công',
    'logout_success': 'Đăng xuất thành công'
}
