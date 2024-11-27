Característica: Detalle salidas
    Como usuario del sistema 
    deseo poder gestionar los detalles
    de las salidas

    Escenario: Ver detalle de un libro
        Dado que ingreso al sistema 
        Y entro al url "http://localhost:8001/salidas/lista/"
        Cuando presiono el boton para ver el detalle de la salida con folio "12346"
        Entonces puedo ver el detalle de la salida con folio "12346"

    Escenario: Añadir un libro a la salida
        Dado que ingreso al sistema 
        Y entro al url "http://localhost:8001/salidas/lista/"
        Cuando presiono el boton para ver el detalle de la salida con folio "12346"
        Y agrego el libro "Libro chido" con "12" cantidad
        Y "12" unidades por caja
        Y presiono el boton de agregar libro
        Entonces puedo ver dentro de los detalles de la salida "Libro chido - Cantidad: 12"

    Escenario: Eliminar detalle libro
        Dado que ingreso al sistema 
        Y entro al url "http://localhost:8001/salidas/lista/"
        Cuando presiono el boton para ver el detalle de la salida con folio "12346"
        Y agrego el libro "Libro chido" con "12" cantidad
        Y "12" unidades por caja
        Y presiono el boton de agregar libro
        Y despues presiono el botón eliminar para el libro "Libro chido"
        Entonces veo que el libro "Libro chido" ya no está en la lista de libros

    