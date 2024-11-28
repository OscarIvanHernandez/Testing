from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time


@given(u'que ingreso al sistema')
def ingreso_sistema(context):
    context.driver = webdriver.Chrome()

# Escenario: Registro exitoso del programa


@given(u'entro a la página de programas')
def entrar_a_pagina_registro(context):
    context.driver.get('http://127.0.0.1:8000/programas/')
    time.sleep(1)


@given(u'presiono el boton Agregar nuevo programa')
def step_impl(context):
    time.sleep(1)
    context.driver.find_element(By.ID, 'btnCrear').click()


@given(u'registro el programa con nombre "{nombre_programa}", descripción "{descripcion}", clave de programa "{clave_programa}" y estatus "{estatus_programa}"')
def registrar_programa(context, nombre_programa, descripcion, clave_programa, estatus_programa):
    context.driver.find_element(
        By.NAME, 'nombre_programa').send_keys(nombre_programa)
    context.driver.find_element(By.NAME, 'descripcion').send_keys(descripcion)
    context.driver.find_element(
        By.NAME, 'clave_programa').send_keys(clave_programa)
    estatus_dropdown = context.driver.find_element(
        By.ID, 'id_estatus_programa')
    for option in estatus_dropdown.find_elements(By.TAG_NAME, 'option'):
        if option.text == estatus_programa:
            option.click()
            break


@when(u'presiono el boton Agregar')
def Uso_boton(context):
    time.sleep(1)
    context.driver.find_element(By.ID, 'btnAgregar').click()


@then(u'puedo ver el programa  "{programa}" en la lista de programas.')
def ver_programa_en_lista_programas(context, programa):

    WebDriverWait(context.driver, 5).until(
        EC.visibility_of_element_located((By.ID, 'tbResultados'))
    )

    tb_resultados = context.driver.find_element(By.ID, 'tbResultados')
    trs = tb_resultados.find_elements(By.TAG_NAME, 'tr')

    listaProgramas = []
    for tr in trs:
        tds = tr.find_elements(By.TAG_NAME, 'td')
        listaProgramas.append(tds[1].text)
        break

    time.sleep(1)
