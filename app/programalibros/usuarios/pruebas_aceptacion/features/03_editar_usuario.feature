Característica: Editar usuario
    Como administrador del sistema
    quiero editar un usuario
    para cambiarle el nombre de usuario

    Escenario: Edición exitosa de usuario
        Dado que ingreso al sistema
        Y ingreso mi usuario "soje" y contraseña "soje"
        Y presiono el botón Identificarse
        Y entro a la página de lista de usuarios
        Cuando presiono el botón "Editar" en el username de "cajero"
        Y cambio el nombre de usuario a "cajero2"
        Entonces puedo ver el usuario "cajero2" en la lista de usuarios.