Característica: Creación de programas
    Como administrador del almacen central, en el sistema 
    quiero registrtar un programa
    Para gestionar correctamente los programas de los libros

    Escenario: Registro exitoso del programa
        Dado que ingreso al sistema
        Y entro a la página de programas
        Y presiono el boton Agregar nuevo programa 
        Y registro el programa con nombre "Programa de Matemáticas", descripción "Programa enfocado en libros de matemáticas", clave de programa "MAT001" y estatus "Activo"
        Cuando presiono el boton Agregar
        Entonces puedo ver el programa  "Programa de Matemáticas" en la lista de programas.

