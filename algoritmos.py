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