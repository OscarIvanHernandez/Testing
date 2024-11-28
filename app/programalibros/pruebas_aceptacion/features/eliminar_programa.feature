Característica: Eliminación de programas
    Como administrador del almacén central, en el sistema
    Quiero eliminar un programa existente
    Para mantener actualizada la lista de programas de los libros

    Escenario: Eliminación exitosa del programa
        Dado que ingreso al sistema
        Y entro a la página de programas
        Y puedo ver el programa con la clave "MAT001" en la lista de programas
        Cuando hago clic en el botón Eliminar
        Entonces puedo ver que el programa con clave "MAT001" ya no debería estar visible en la lista de programas.
