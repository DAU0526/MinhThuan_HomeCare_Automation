"""
Initialization file for QA Automation framework
Ensures all modules are properly imported
"""

import sys
import os

# Add project root to path
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# Import page objects
from pages.BasePage import BasePage
from pages.HomePage import HomePage
from pages.LoginPage import LoginPage
from pages.BookingPage import BookingPage

# Import keywords
from keywords.CommonKeywords import CommonKeywords

# Import test data
from resources.test_data import *

# Import config
from config.settings import *

__all__ = [
    'BasePage',
    'HomePage',
    'LoginPage',
    'BookingPage',
    'CommonKeywords',
]
