Característica: Editar programa
    Como administrador del almacen central, en el sistema
    Deseo editar un programa existente
    Para actualizar la información de los programas registrados

    Escenario: Página de edición de un programa
        Dado que ingreso al sistema
        Y entro a la página de programas
        Y puedo ver el programa "Programa de Matemáticas" de clave "MAT001"
        Cuando hago clic en el botón Editar del programa "Programa de Matemáticas" con clave "MAT001" en la lista de programas
        Entonces puedo ver la página de edición del programa con el título "Editar información del programa"
        Y edito el nombre "Programa de Matemáticas" con "Programa de Historia"
        Y hago clic en el botón Agregar
        Entonces puedo ver el programa actualizado con el nombre "Programa de Historia"

        