Característica: Salidas
    Como usuario del sistema 
    deseo poder gestionar las salidas

    Escenario: Pagina principal
        Dado que ingreso al sistema 
        Cuando ingreso a la url "http://localhost:8001/salidas/lista/"
        Entonces puedo ver la página principal de salidas con el mensaje "Lista salidas"

    Escenario: Regitro exitoso de salida
        Dado que ingreso al sistema
        Y entro a la página para añadir una nueva salida con el url "http://localhost:8001/salidas/nueva/"
        Y registro la salida con folio "12346", centro de trabajo origen "3333"
        Y centro de trabajo destino "99889", fecha de salida "12/12/2023"
        Y entrega "Entregador", y recibe "Recibidor"
        Y con observaciones "Ninguna", y ciclo escolar "Agosto 2024"
        Y usuario "384924"
        Cuando presiono el botón Agregar
        Entonces puedo ver la salida con folio "12346" en la lista

    Escenario: Edición de una salida 
        Dado que ingreso al sistema
        Y que ya he agregado una salida, la cual se puede ver en el url "http://localhost:8001/salidas/lista/"
        Cuando presiono la opción de editar, para la salida con folio "12346"
        Entonces puedo ver la pantalla para edición de la salida
    
    Escenario: Eliminación de una salida
        Dado que ingreso al sistema
        Y entro al url "http://localhost:8001/salidas/lista/"
        Cuando presiono la opción de eliminar, para la salida con folio "12346"
        Entonces puedo ver que la salida con el folio "12346" ya no existe
        


