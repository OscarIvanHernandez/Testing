from behave import when
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


@when(u'cambio el nombre de usuario a "{username}"')
def step_impl(context, username):
    username_field = context.driver.find_element(By.NAME, 'username')
    username_field.clear()
    username_field.send_keys(username)
    context.driver.find_element(By.NAME, 'username').send_keys(Keys.RETURN)
