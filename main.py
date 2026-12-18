from productos import productos
from algoritmos import voraz, backtracking

print("POR SI ACASO.")
print("Tus caprichos, bien calculados.")
print("--------------------------------")

presupuesto = int(input("Introduce tu presupuesto en euros: "))


# Funcion para mostrar los resultados

def mostrar_resultados(nombre, seleccionados, gasto, satisfaccion):

    print("\nRESULTADO DEL ALGORITMO", nombre)
    print("--------------------------------")

    for producto in seleccionados:
        print(producto["nombre"], "-", producto["tienda"],
              "-", producto["precio_rebajado"], "€")

    print("--------------------------------")
    print("Presupuesto inicial:", presupuesto, "€")
    print("Dinero gastado:", gasto, "€")
    print("Dinero restante:", presupuesto - gasto, "€")
    print("Satisfaccion total:", satisfaccion)
    print("Productos seleccionados:", len(seleccionados))


# Algoritmo voraz

seleccion_v, gasto_v, satisfaccion_v = voraz(productos, presupuesto)

mostrar_resultados("VORAZ", seleccion_v, gasto_v, satisfaccion_v)


# Algoritmo Backtracking

seleccion_b, gasto_b, satisfaccion_b = backtracking(productos, presupuesto)

mostrar_resultados("BACKTRACKING", seleccion_b, gasto_b, satisfaccion_b)