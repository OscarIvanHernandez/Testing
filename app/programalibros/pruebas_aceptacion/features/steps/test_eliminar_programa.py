from behave import given, when, then
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time


@given(u'puedo ver el programa con la clave "{clave}" en la lista de programas')
def buscar_programa(context, clave):
    WebDriverWait(context.driver, 1).until(
        EC.visibility_of_element_located((By.ID, 'tbResultados'))
    )

    tb_resultados = context.driver.find_element(By.ID, 'tbResultados')
    trs = tb_resultados.find_elements(By.TAG_NAME, 'tr')

    programa_encontrado = False

    for tr in trs:
        tds = tr.find_elements(By.TAG_NAME, 'td')
        if len(tds) > 1:
            clave_programa = tds[2].text.strip()

            if clave_programa == clave:
                context.tr_fila_encontrada = tr
                programa_encontrado = True
                break

    assert programa_encontrado, f'No se encontró el programa con clave "{clave}" en la lista de programas.'


@when(u'hago clic en el botón Eliminar')
def usar_btnEliminar(context):
    time.sleep(1)
    tr = context.tr_fila_encontrada

    boton_borrar = tr.find_element(By.ID, 'btnBorrar')
    boton_borrar.click()


@then(u'puedo ver que el programa con clave "{clave}" ya no debería estar visible en la lista de programas.')
def step_impl(context, clave):

    WebDriverWait(context.driver, 5).until(
        EC.visibility_of_element_located((By.ID, 'tbResultados'))
    )

    tb_resultados = context.driver.find_element(By.ID, 'tbResultados')
    trs = tb_resultados.find_elements(By.TAG_NAME, 'tr')

    programa_encontrado = False

    for tr in trs:
        tds = tr.find_elements(By.TAG_NAME, 'td')

        if len(tds) > 2:
            clave_programa = tds[2].text.strip()

            if clave_programa == clave:
                programa_encontrado = True
                break

    assert not programa_encontrado, f"El programa con clave '{clave}' todavía está visible en la lista de programas."
