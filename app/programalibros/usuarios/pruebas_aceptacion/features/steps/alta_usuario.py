from behave import given, when, then
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time


@given(u'presiono el botón Identificarse')
def step_impl(context):
    context.driver.find_element(By.NAME, 'password').send_keys(Keys.RETURN)
    time.sleep(1)


@given(u'entro a la página de registro de usuarios')
def step_impl(context):
    context.driver.get("http://localhost:8000/usuarios/nuevo")


@given(u'registro el usuario con nombre "{username}", con la contraseña "{password}"')
def step_impl(context, username, password):
    context.driver.find_element(By.NAME, 'username').send_keys(username)
    context.driver.find_element(By.NAME, 'password').send_keys(password)


@when(u'presiono el botón Agregar')
def step_impl(context):
    time.sleep(1)
    context.driver.find_element(By.ID, 'btnAgregar').click()
    time.sleep(1)


@then(u'puedo ver el usuario "{usuario}" en la lista de usuarios.')
def step_impl(context, usuario):
    tb_resultados = context.driver.find_element(By.ID, 'tbResultados')
    trs = tb_resultados.find_elements(By.TAG_NAME, 'tr')

    usuarios = []
    for tr in trs:
        tds = tr.find_elements(By.TAG_NAME, 'td')
        usuarios.append(tds[1].text)

    assert usuario in usuarios, \
        f"El usuario {usuario} no se encuentra en la lista {str(usuarios)}"
