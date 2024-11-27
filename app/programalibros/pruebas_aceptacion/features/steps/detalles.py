from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from time import sleep


@when(u'presiono el boton para ver el detalle de la salida con folio "{folio}"')
def step_impl(context, folio):
    boton_detalle = context.driver.find_element(
        By.XPATH, f"//table[@id='tbResultados']//tr[td[text()='{folio}']]//a[contains(text(), 'Detalle')]")
    boton_detalle.click()


@then(u'puedo ver el detalle de la salida con folio "{folio}"')
def step_impl(context, folio):
    mensaje_obtenido = context.driver.find_element(
        By.ID, 'titulo_detalle_salida').text
    assert mensaje_obtenido == 'Agregar libros a la salida '+folio, \
        f"El mensaje obtenido es {mensaje_obtenido}"


@when(u'agrego el libro "{nombre_libro}" con "{cantidad}" cantidad')
def step_impl(context, nombre_libro, cantidad):
    select = Select(context.driver.find_element(By.ID, 'id_idLibro'))
    select.select_by_visible_text(nombre_libro)
    context.driver.find_element(By.ID, 'id_cantidad').send_keys(cantidad)


@when(u'"{unidades}" unidades por caja')
def step_impl(context, unidades):
    context.driver.find_element(By.ID, 'id_unidadesCaja').send_keys(unidades)


@when(u'presiono el boton de agregar libro')
def step_impl(context):
    boton_agregar = context.driver.find_element(
        By.NAME, 'agregar_libro_salida')
    boton_agregar.click()


@then(u'puedo ver dentro de los detalles de la salida "{detalle_salida}"')
def step_impl(context, detalle_salida):
    sleep(1)
    lista_libros = context.driver.find_element(By.XPATH, "//ul")
    assert detalle_salida in lista_libros.text, f"No se encontró el libro."


@when(u'despues presiono el botón eliminar para el libro "{libro}"')
def step_impl(context, libro):
    sleep(1)
    libro_elemento = context.driver.find_element(
        By.XPATH, f"//ul/li[contains(text(), '{libro}')]")
    boton_eliminar = libro_elemento.find_element(
        By.XPATH, ".//a[contains(text(), 'Eliminar')]")
    boton_eliminar.click()


@then(u'veo que el libro "{libro}" ya no está en la lista de libros')
def step_impl(context, libro):
    sleep(1)
    lista_libros = context.driver.find_element(By.XPATH, "//ul")
    assert libro not in lista_libros.text
