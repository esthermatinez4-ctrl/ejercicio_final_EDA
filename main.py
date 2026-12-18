from productos import productos

print("CATALOGO DE PRODUCTOS")
print("---------------------")

for producto in productos:

    ahorro = producto["precio_original"] - producto["precio_rebajado"]

    print("Producto:", producto["nombre"])
    print("Tienda:", producto["tienda"])
    print("Precio original:", producto["precio_original"], "€")
    print("Precio rebajado:", producto["precio_rebajado"], "€")
    print("Ahorro:", ahorro, "€")
    print("Preferencia:", producto["preferencia"])
    print("---------------------")