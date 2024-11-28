from behave import given, when, then
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time


# Escenario: Página de edición de un programa

@given(u'puedo ver el programa "{nombre_programa}" de clave "{clave}"')
def ver_programa(context, nombre_programa, clave):

    WebDriverWait(context.driver, 1).until(
        EC.visibility_of_element_located((By.ID, 'tbResultados'))
    )

    tb_resultados = context.driver.find_element(By.ID, 'tbResultados')
    trs = tb_resultados.find_elements(By.TAG_NAME, 'tr')

    programa_encontrado = False

    for tr in trs:
        tds = tr.find_elements(By.TAG_NAME, 'td')
        if len(tds) > 1:
            nombre = tds[1].text.strip()

            if nombre == nombre_programa:
                context.tr_fila_encontrada = tr
                programa_encontrado = True
                break

    assert programa_encontrado, f'No se encontró el programa "{nombre}" con clave "{clave}" en la lista de programas.'


@when(u'hago clic en el botón Editar del programa "{nombre}" con clave "{clave}" en la lista de programas')
def boton_editar(context, nombre, clave):
    time.sleep(1)
    tr = context.tr_fila_encontrada

    boton_editar = tr.find_element(By.ID, 'btnEditar')
    boton_editar.click()


@then(u'puedo ver la página de edición del programa con el título "{titulo}"')
def pagina_editar(context, titulo):
    titulo_obtenido = context.driver.find_element(By.NAME, 'titulo').text
    assert titulo in titulo_obtenido, \
        f'El titulo esperado es {titulo} y el obtenido es {titulo_obtenido}'
    time.sleep(1)


@then(u'edito el nombre "{nombre_programa}" con "{nuevo_nombre}"')
def editar_nombre(context, nombre_programa, nuevo_nombre):
    WebDriverWait(context.driver, 1).until(
        EC.visibility_of_element_located((By.NAME, 'nombre_programa'))
    )
    nombre_a_cambiar = context.driver.find_element(By.NAME, 'nombre_programa')
    nombre_a_cambiar.clear()
    nombre_a_cambiar.send_keys(nuevo_nombre)


@then(u'hago clic en el botón Agregar')
def uso_btn(context):

    time.sleep(1)
    context.driver.find_element(By.ID, 'btnAgregar').click()


@then(u'puedo ver el programa actualizado con el nombre "{nombre_programa}"')
def buscar_programa_actualizado(context, nombre_programa):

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
