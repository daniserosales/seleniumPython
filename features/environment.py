"""Behave environment configuration and hooks"""

import logging

logging.basicConfig(filename='behave.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')


# Uncomment the after_scenario hook below to automatically close the browser after tests
# For demonstration purposes, the browser window is kept open by default

import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from config import EXPLICIT_WAIT_TIMEOUT


def before_scenario(context, scenario):
    """Initialize browser before each scenario and attach to context."""
    try:
        chrome_options = Options()
        service = Service(ChromeDriverManager().install())
        context.driver = webdriver.Chrome(service=service, options=chrome_options)
        # Keep a reference to the Service so we can stop it explicitly later
        context._driver_service = service
        context.driver.implicitly_wait(5)
        logging.info("Browser started for scenario: %s", scenario.name)
    except Exception:
        logging.exception("Failed to start browser for scenario")
        raise


# def after_scenario(context, scenario):
#     """Close the browser after each scenario."""
#     if hasattr(context, 'driver') and context.driver:
#         try:
#             context.driver.quit()
#             logging.info("Browser closed for scenario: %s", scenario.name)
#         except Exception:
#             logging.exception("Error while quitting driver for scenario: %s", scenario.name)
#     # Ensure the chromedriver service is also stopped to avoid orphan processes
#     if hasattr(context, '_driver_service') and context._driver_service:
#         try:
#             context._driver_service.stop()
#             logging.info("Chromedriver service stopped for scenario: %s", scenario.name)
#         except Exception:
#             logging.exception("Error while stopping chromedriver service for scenario: %s", scenario.name)



