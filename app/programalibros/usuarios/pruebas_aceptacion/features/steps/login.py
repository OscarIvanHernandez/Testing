from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time


@given(u'que ingreso al sistema')
def step_impl(context):
    context.driver = webdriver.Chrome()


@given(u'ingreso mi usuario "{username}" y contraseña "{password}"')
def step_impl(context, username, password):
    context.driver.get('http://localhost:8000/usuarios/login')
    context.driver.find_element(By.NAME, 'username').send_keys(username)
    context.driver.find_element(By.NAME, 'password').send_keys(password)


@when(u'presiono el botón Identificarse')
def step_impl(context):
    context.driver.find_element(By.NAME, 'password').send_keys(Keys.RETURN)
    time.sleep(1)


@then(u'puedo ver el mensaje de "{mensaje}"')
def step_impl(context, mensaje):
    mensaje_obtenido = context.driver.find_element(By.CLASS_NAME, 'msj').text
    assert mensaje in mensaje_obtenido, \
        f"El mensaje esperado es {mensaje} y el obtenido es {mensaje_obtenido}"
    time.sleep(0.1)
