from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from time import sleep


@given(u'que ingreso al sistema')
def step_impl(context):
    context.driver = webdriver.Chrome()


@when(u'ingreso a la url "{url}"')
def step_impl(context, url):
    context.driver.get(url)
    sleep(1)


@then(u'puedo ver la página principal de salidas con el mensaje "{mensaje}"')
def step_impl(context, mensaje):
    mensaje_obtenido = context.driver.find_element(
        By.ID, 'titulo_salidas').text
    assert mensaje_obtenido == mensaje, \
        f"El mensaje obtenido es {mensaje_obtenido} y el mensaje esperado es {mensaje}"


@given(u'entro a la página para añadir una nueva salida con el url "{url}"')
def step_impl(context, url):
    context.driver.get(url)
    sleep(1)


@given(u'registro la salida con folio "{folio}", centro de trabajo origen "{ctOrigen}"')
def step_impl(context, folio, ctOrigen):
    context.driver.find_element(By.NAME, 'folioSalida').send_keys(folio)
    context.driver.find_element(By.NAME, 'claveCtOrigen').send_keys(ctOrigen)


@given(u'centro de trabajo destino "{ctDestino}", fecha de salida "{fecha}"')
def step_impl(context, ctDestino, fecha):
    context.driver.find_element(By.NAME, 'claveCtDestino').send_keys(ctDestino)
    context.driver.find_element(By.NAME, 'fechaSalida').send_keys(fecha)


@given(u'entrega "{entrega}", y recibe "{recibe}"')
def step_impl(context, entrega, recibe):
    context.driver.find_element(By.NAME, 'entrega').send_keys(entrega)
    context.driver.find_element(By.NAME, 'recibe').send_keys(recibe)


@given(u'con observaciones "{observaciones}", y ciclo escolar "{ciclo}"')
def step_impl(context, observaciones, ciclo):
    context.driver.find_element(
        By.NAME, 'observaciones').send_keys(observaciones)
    context.driver.find_element(
        By.NAME, 'clicloEscolarSalida').send_keys(ciclo)


@given(u'usuario "{usuario}"')
def step_impl(context, usuario):
    context.driver.find_element(By.NAME, 'idUsuario').send_keys(usuario)


@when(u'presiono el botón Agregar')
def step_impl(context):
    sleep(1)
    context.driver.find_element(By.ID, 'boton_agregar_salida').click()
    sleep(1)


@then(u'puedo ver la salida con folio "{folio}" en la lista')
def step_impl(context, folio):
    fila = context.driver.find_element(
        By.XPATH, f"//table[@id='tbResultados']//td[text()='{folio}']")
    assert fila.text == folio, \
        f"El mensaje obtenido es {fila.text} y el mensaje esperado es {folio}"


@given(u'que ya he agregado una salida, la cual se puede ver en el url "{url}"')
def step_impl(context, url):
    context.driver.get(url)
    sleep(1)


@when(u'presiono la opción de editar, para la salida con folio "{folio}"')
def step_impl(context, folio):
    boton_editar = context.driver.find_element(
        By.XPATH, f"//table[@id='tbResultados']//tr[td[text()='{folio}']]//a[contains(text(), 'Editar')]")
    boton_editar.click()
    sleep(1)


@then(u'puedo ver la pantalla para edición de la salida')
def step_impl(context):
    mensaje_obtenido = context.driver.find_element(
        By.ID, 'titulo_salidas_act').text
    assert mensaje_obtenido == 'Actualizar salida'


@given(u'entro al url "{url}"')
def step_impl(context, url):
    context.driver.get(url)
    sleep(1)


@when(u'presiono la opción de eliminar, para la salida con folio "{folio}"')
def step_impl(context, folio):
    boton_eliminar = context.driver.find_element(
        By.XPATH, f"//table[@id='tbResultados']//tr[td[text()='{folio}']]//a[contains(text(), 'Eliminar')]")
    boton_eliminar.click()
    sleep(2)


@then(u'puedo ver que la salida con el folio "{folio}" ya no existe')
def step_impl(context, folio):
    filas_encontradas = context.driver.find_elements(
        By.XPATH, f"//table[@id='tbResultados']//tr[td[text()='{folio}']]")
    assert len(
        filas_encontradas) == 0, f"La fila con el folio {folio} aún existe."
