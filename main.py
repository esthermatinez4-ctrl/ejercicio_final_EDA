from productos import productos
from algoritmos import voraz

print("POR SI ACASO.")
print("Tus caprichos, bien calculados.")
print("--------------------------------")

presupuesto = int(input("Introduce tu presupuesto en euros: "))

seleccionados, gasto, satisfaccion = voraz(productos, presupuesto)

print("\nRESULTADO DEL ALGORITMO VORAZ")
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