Característica: Baja de usuario
    Como administrador del sistema
    quiero dar de baja un usuario
    para que ya no esté en el sistema

    Escenario: Baja exitosa de usuario
        Dado que ingreso al sistema
        Y ingreso mi usuario "soje" y contraseña "soje"
        Y presiono el botón Identificarse
        Y entro a la página de lista de usuarios
        Cuando presiono el botón "Eliminar" en el username de "cajero2"
        Y confirmo la acción de eliminar
        Entonces no puedo ver el usuario "cajero2" en la lista de usuarios.

    Escenario: Baja no exitosa de usuario
        Dado que ingreso al sistema
        Y ingreso mi usuario "soje" y contraseña "soje"
        Y presiono el botón Identificarse
        Y entro a la página de lista de usuarios
        Cuando presiono el botón "Eliminar" en el username de "erik"
        Y no confirmo la acción de eliminar
        Entonces puedo ver el usuario "erik" en la lista de usuarios.