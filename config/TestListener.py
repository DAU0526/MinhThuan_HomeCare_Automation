"""
Listener for Robot Framework
Captures screenshots on failure and generates reports
"""

from robot.api import logger
import os


class TestListener:
    ROBOT_LISTENER_API_VERSION = 2

    def __init__(self):
        self.test_start_time = None
        self.suite_start_time = None

    def start_suite(self, name, attrs):
        """Called when test suite starts"""
        logger.info(f"Starting test suite: {name}")
        self.suite_start_time = attrs['start_time']

    def end_suite(self, name, attrs):
        """Called when test suite ends"""
        passed = attrs['statistics']['passed']['total']
        failed = attrs['statistics']['failed']['total']
        logger.info(f"Test suite {name} completed - Passed: {passed}, Failed: {failed}")

    def start_test(self, name, attrs):
        """Called when test starts"""
        logger.info(f"Starting test: {name}")
        self.test_start_time = attrs['start_time']

    def end_test(self, name, attrs):
        """Called when test ends"""
        if attrs['status'] == 'FAIL':
            logger.error(f"Test FAILED: {name}")
            if 'message' in attrs:
                logger.error(f"Failure message: {attrs['message']}")
        else:
            logger.info(f"Test PASSED: {name}")

    def log_message(self, message):
        """Process log messages"""
        if message['level'] == 'ERROR':
            logger.error(message['message'])
        elif message['level'] == 'WARN':
            logger.warn(message['message'])
