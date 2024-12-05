Característica: Inicio de sesión
    Como usuario del sistema
    necesito cerrar sesión
    para no ocupar más el sistema.

    Escenario: Logout correcto
        Dado que ingreso al sistema
        Y ingreso mi usuario "soje" y contraseña "soje"
        Cuando presiono el botón Identificarse
        Y presiono el botón logout
        Entonces puedo ver el mensaje de "Iniciar sesión"