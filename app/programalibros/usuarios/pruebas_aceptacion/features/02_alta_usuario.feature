Característica: Alta de usuario
    Como administrador del sistema
    quiero dar de alta un usuario
    para darsela a un trabajador

    Escenario: Registro exitoso de usuario
        Dado que ingreso al sistema
        Y ingreso mi usuario "soje" y contraseña "soje"
        Y presiono el botón Identificarse
        Y entro a la página de registro de usuarios
        Y registro el usuario con nombre "cajero", con la contraseña "cajero"
        Cuando presiono el botón Agregar
        Entonces puedo ver el usuario "cajero" en la lista de usuarios.
