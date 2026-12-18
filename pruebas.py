import time
from productos import productos
from algoritmos import voraz, backtracking


# Funcion para medir el tiempo medio de ejecucion

def medir_tiempo(algoritmo, productos, presupuesto):

    repeticiones = 10

    inicio = time.perf_counter()

    for i in range(repeticiones):
        seleccionados, gasto, satisfaccion = algoritmo(productos, presupuesto)

    fin = time.perf_counter()

    tiempo_medio = (fin - inicio) / repeticiones

    return gasto, satisfaccion, tiempo_medio * 1000


# Presupuestos que vamos a probar

presupuestos = [50, 100, 150, 200, 250, 300]


# Comparacion de los algoritmos

for presupuesto in presupuestos:

    print("\nPRESUPUESTO:", presupuesto, "€")
    print("--------------------------------")

    gasto_v, satisfaccion_v, tiempo_v = medir_tiempo(
        voraz, productos, presupuesto
    )

    gasto_b, satisfaccion_b, tiempo_b = medir_tiempo(
        backtracking, productos, presupuesto
    )

    print("ALGORITMO VORAZ")
    print("Gasto:", gasto_v, "€")
    print("Satisfaccion:", satisfaccion_v)
    print("Tiempo:", round(tiempo_v, 5), "ms")

    print("\nALGORITMO BACKTRACKING")
    print("Gasto:", gasto_b, "€")
    print("Satisfaccion:", satisfaccion_b)
    print("Tiempo:", round(tiempo_b, 5), "ms")

    print("--------------------------------")