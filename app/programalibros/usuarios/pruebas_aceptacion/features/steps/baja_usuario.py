from behave import given, when, then
from selenium.webdriver.common.by import By
import time


@given(u'entro a la página de lista de usuarios')
def step_impl(context):
    context.driver.get("http://localhost:8000/usuarios/lista")
    time.sleep(1)


@when(u'presiono el botón "{btnname}" en el username de "{username}"')
def step_impl(context, username, btnname):
    user_row = context.driver.find_element(
        By.XPATH, f"//tr[td[text()='{username}']]")
    action_button = user_row.find_element(
        By.XPATH, f".//a[contains(text(), '{btnname}')]")
    action_button.click()
    time.sleep(1)


@when(u'confirmo la acción de eliminar')
def step_impl(context):
    alert = context.driver.switch_to.alert
    alert.accept()
    time.sleep(1)


@when(u'no confirmo la acción de eliminar')
def step_impl(context):
    alert = context.driver.switch_to.alert
    alert.dismiss()
    time.sleep(1)


@then(u'no puedo ver el usuario "{username}" en la lista de usuarios.')
def step_impl(context, username):
    # Espera a que se actualice la página después de eliminar el usuario
    time.sleep(1)
    users_list = context.driver.find_elements(
        By.XPATH, f"//tr[td[text()='{username}']]")
    assert len(
        users_list) == 0, f"El usuario '{username}' todavía aparece en la lista de usuarios"
