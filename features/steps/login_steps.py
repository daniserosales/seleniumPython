from behave import given, when, then
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@given('user is on the login page')
def go_to_login_page(context):
    context.driver.get("https://www.saucedemo.com")

@when('user enter username')
def enter_username(context):
    username_field = context.driver.find_element(By.ID, "user-name")
    username_field.send_keys("standard_user")
@when('user enter password')
def enter_password(context):
    password_field = context.driver.find_element(By.ID, "password")
    password_field.send_keys("secret_sauce")

@when('user click the login button')
def click_login_button(context):
    login_button = context.driver.find_element(By.ID, "login-button")
    login_button.click()

@then('user should be redirected to the homepage')
def verify_homepage(context):
    WebDriverWait(context.driver, 10).until(EC.url_contains("inventory.html"))
    assert "inventory.html" in context.driver.current_url, "User was not redirected to the homepage"
