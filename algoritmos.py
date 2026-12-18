# Calcula la relacion entre preferencia y precio

def calcular_ratio(producto):
    return producto["preferencia"] / producto["precio_rebajado"]


# Algoritmo voraz

def voraz(productos, presupuesto):

    seleccionados = []
    gasto_total = 0
    satisfaccion_total = 0

    # Ordenamos los productos de mayor a menor ratio
    ordenados = sorted(productos, key=calcular_ratio, reverse=True)

    # Recorremos los productos ordenados
    for producto in ordenados:

        precio = producto["precio_rebajado"]

        # Comprobamos si podemos comprar el producto
        if gasto_total + precio <= presupuesto:

            seleccionados.append(producto)
            gasto_total += precio
            satisfaccion_total += producto["preferencia"]

    return seleccionados, gasto_total, satisfaccion_total
# Algoritmo Backtracking con poda

def backtracking(productos, presupuesto):

    mejor_seleccion = []
    mejor_gasto = 0
    mejor_satisfaccion = 0

    def explorar(indice, seleccionados, gasto, satisfaccion):

        nonlocal mejor_seleccion, mejor_gasto, mejor_satisfaccion

        # Poda: descartamos las combinaciones que superan el presupuesto
        if gasto > presupuesto:
            return

        # Caso base: hemos recorrido todos los productos
        if indice == len(productos):

            if (satisfaccion > mejor_satisfaccion or
                (satisfaccion == mejor_satisfaccion and gasto < mejor_gasto)):

                mejor_seleccion = seleccionados.copy()
                mejor_gasto = gasto
                mejor_satisfaccion = satisfaccion

            return

        producto = productos[indice]

        # Opcion 1: comprar el producto
        seleccionados.append(producto)

        explorar(indice + 1,
                 seleccionados,
                 gasto + producto["precio_rebajado"],
                 satisfaccion + producto["preferencia"])

        # Deshacemos la ultima decision
        seleccionados.pop()

        # Opcion 2: no comprar el producto
        explorar(indice + 1, seleccionados, gasto, satisfaccion)

    # Comenzamos sin productos seleccionados
    explorar(0, [], 0, 0)

    return mejor_seleccion, mejor_gasto, mejor_satisfaccion