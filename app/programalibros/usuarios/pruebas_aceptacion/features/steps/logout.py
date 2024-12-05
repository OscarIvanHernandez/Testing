from behave import when
from selenium.webdriver.common.by import By


@when(u'presiono el botón logout')
def step_impl(context):
    logout_button = context.driver.find_element(
        By.XPATH, "//button[@type='submit' and text()='logout']")
    logout_button.click()
