import tkinter as tk
from tkinter import messagebox
import time

from productos import productos
from algoritmos import voraz, backtracking


# Colores de la aplicacion

CREMA = "#FCF9F5"
BURDEOS = "#722F46"
ROSA = "#E8C4CE"
ROSA_CLARO = "#FAEFF2"
TEXTO = "#403336"
BLANCO = "#FFFFFF"


# Medir el tiempo de ejecucion de un algoritmo

def medir(algoritmo, prendas, presupuesto):

    inicio = time.perf_counter()

    seleccion, gasto, puntos = algoritmo(prendas, presupuesto)

    tiempo = (time.perf_counter() - inicio) * 1000

    return seleccion, gasto, puntos, tiempo


# Crear las tarjetas de resultados

def crear_tarjeta(panel, columna, nombre, resultado, presupuesto):

    seleccion, gasto, puntos, tiempo = resultado

    tarjeta = tk.Frame(panel, bg=BLANCO,
                       highlightbackground=ROSA, highlightthickness=1)

    tarjeta.grid(row=0, column=columna, padx=10, sticky="nsew")

    tk.Label(tarjeta, text=nombre, font=("Georgia", 19, "bold italic"),
             bg=ROSA, fg=BURDEOS).pack(fill="x", ipady=12)

    # Lista de prendas seleccionadas

    marco = tk.Frame(tarjeta, bg=BLANCO)
    marco.pack(fill="both", expand=True, padx=15, pady=12)

    lista = tk.Listbox(marco, font=("Segoe UI", 10),
                       bg=BLANCO, fg=TEXTO, relief="flat",
                       highlightthickness=0, height=7,
                       selectbackground=ROSA_CLARO,
                       selectforeground=BURDEOS)

    barra = tk.Scrollbar(marco, command=lista.yview)
    lista.configure(yscrollcommand=barra.set)

    barra.pack(side="right", fill="y")
    lista.pack(side="left", fill="both", expand=True)

    # Calcular el ahorro

    ahorro = 0

    for prenda in seleccion:

        precio = prenda["precio_rebajado"]
        ahorro += prenda["precio_original"] - precio

        lista.insert(tk.END,
                     f"{prenda['nombre']} - {prenda['tienda']} - {precio} €")

    # Resumen de la compra

    resumen = tk.Frame(tarjeta, bg=ROSA_CLARO)
    resumen.pack(fill="x", padx=15, pady=(0, 15))
    resumen.columnconfigure(0, weight=1)

    datos = [
        ("Prendas seleccionadas", len(seleccion)),
        ("Dinero gastado", f"{gasto} €"),
        ("Dinero restante", f"{presupuesto - gasto} €"),
        ("Ahorro en rebajas", f"{ahorro} €"),
        ("Satisfacción total", f"{puntos} puntos"),
        ("Tiempo de ejecución", f"{tiempo:.5f} ms")
    ]

    for fila, (etiqueta, valor) in enumerate(datos):

        tk.Label(resumen, text=etiqueta, font=("Segoe UI", 10),
                 bg=ROSA_CLARO, fg=TEXTO).grid(
                     row=fila, column=0, sticky="w", padx=12, pady=4)

        tk.Label(resumen, text=valor, font=("Segoe UI", 10, "bold"),
                 bg=ROSA_CLARO, fg=BURDEOS).grid(
                     row=fila, column=1, sticky="e", padx=12)


# Ventana de resultados

def mostrar_resultados(ventana, presupuesto, greedy, exacto):

    vista = tk.Toplevel(ventana)
    vista.title("Resultados de mi compra")
    vista.geometry("950x680")
    vista.configure(bg=CREMA)

    tk.Label(vista, text="Tu compra ideal.",
             font=("Georgia", 28, "bold italic"),
             bg=CREMA, fg=BURDEOS).pack(pady=(25, 5))

    tk.Label(vista, text=f"Presupuesto disponible: {presupuesto} €",
             font=("Segoe UI", 13),
             bg=CREMA, fg=TEXTO).pack(pady=(0, 15))

    panel = tk.Frame(vista, bg=CREMA)
    panel.pack(fill="both", expand=True, padx=30, pady=10)

    panel.rowconfigure(0, weight=1)

    for columna in (0, 1):
        panel.columnconfigure(columna, weight=1, uniform="tarjetas")

    crear_tarjeta(panel, 0, "Greedy", greedy, presupuesto)
    crear_tarjeta(panel, 1, "Backtracking", exacto, presupuesto)

    # Comparacion de los algoritmos

    _, gasto_v, puntos_v, _ = greedy
    _, gasto_b, puntos_b, _ = exacto

    if puntos_b > puntos_v:

        diferencia = puntos_b - puntos_v
        unidad = "punto" if diferencia == 1 else "puntos"

        mensaje = f"Backtracking consigue {diferencia} {unidad} más de satisfacción."

    elif gasto_b < gasto_v:

        mensaje = f"Misma satisfacción, pero Backtracking ahorra {gasto_v - gasto_b} €."

    else:

        mensaje = "Ambos algoritmos consiguen la misma satisfacción y gasto."

    tk.Label(vista, text=mensaje, font=("Segoe UI", 11, "bold"),
             bg=CREMA, fg=BURDEOS).pack(pady=10)

    tk.Button(vista, text="Volver a mi wishlist",
              command=vista.destroy, font=("Segoe UI", 11, "bold"),
              bg=BURDEOS, fg=BLANCO, activebackground=ROSA,
              activeforeground=BURDEOS, cursor="hand2",
              relief="flat", padx=25, pady=10).pack(pady=(5, 20))


# Creacion del catalogo

def crear_catalogo(ventana):

    marco = tk.Frame(ventana, bg=CREMA)
    marco.pack(fill="both", expand=True, padx=50, pady=5)

    # Barra de desplazamiento

    canvas = tk.Canvas(marco, bg=CREMA, highlightthickness=0)

    barra = tk.Scrollbar(marco, command=canvas.yview)
    canvas.configure(yscrollcommand=barra.set)

    barra.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    tabla = tk.Frame(canvas, bg=CREMA)

    tabla_id = canvas.create_window((0, 0), window=tabla, anchor="nw")

    def actualizar_scroll(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def ajustar_ancho(event):
        canvas.itemconfigure(tabla_id, width=event.width)

    def mover_rueda(event):
        canvas.yview_scroll(-int(event.delta / 120), "units")

    tabla.bind("<Configure>", actualizar_scroll)
    canvas.bind("<Configure>", ajustar_ancho)
    ventana.bind("<MouseWheel>", mover_rueda)

    # Funcion para crear las celdas

    def celda(fila, columna, texto, fondo, color=TEXTO, estilo="normal"):

        etiqueta = tk.Label(tabla, text=texto, bg=fondo, fg=color,
                            font=("Segoe UI", 10, estilo))

        etiqueta.grid(row=fila, column=columna, sticky="nsew",
                      ipady=10 if fila == 0 else 0)

    # Encabezados

    columnas = ["♡", "Prenda", "Marca", "Antes", "Ahora",
                "Descuento", "Preferencia"]

    for i, nombre in enumerate(columnas):

        tabla.columnconfigure(i, weight=1)
        celda(0, i, nombre, ROSA, BURDEOS, "bold")

    # Productos del catalogo

    filas = []

    for fila, producto in enumerate(productos, start=1):

        fondo = BLANCO if fila % 2 == 1 else ROSA_CLARO

        marcado = tk.BooleanVar(value=True)
        nota = tk.IntVar(value=producto["preferencia"])

        filas.append((producto, marcado, nota))

        casilla = tk.Checkbutton(tabla, variable=marcado,
                                 bg=fondo, activebackground=fondo)

        casilla.grid(row=fila, column=0, sticky="nsew", ipady=7)

        original = producto["precio_original"]
        precio = producto["precio_rebajado"]

        descuento = round((original - precio) / original * 100)

        celda(fila, 1, producto["nombre"], fondo)
        celda(fila, 2, producto["tienda"], fondo)
        celda(fila, 3, f"{original} €", fondo, "#8E8585", "overstrike")
        celda(fila, 4, f"{precio} €", fondo, BURDEOS, "bold")
        celda(fila, 5, f"-{descuento}%", fondo, BURDEOS, "bold")

        # Preferencia personal

        caja = tk.Frame(tabla, bg=fondo)
        caja.grid(row=fila, column=6, sticky="nsew")

        tk.Spinbox(caja, from_=1, to=10, width=4,
                   textvariable=nota, state="readonly",
                   font=("Segoe UI", 10), justify="center",
                   fg=BURDEOS, relief="flat",
                   buttonbackground=ROSA,
                   readonlybackground=BLANCO).pack(pady=8)

    return filas


# Ventana principal

def iniciar_aplicacion():

    ventana = tk.Tk()
    ventana.title("ahora o nunca.")
    ventana.geometry("1000x750")
    ventana.configure(bg=CREMA)

    entrada = tk.StringVar(value="200")

    # Restablecer los valores iniciales

    def restablecer():

        entrada.set("200")

        for producto, marcado, nota in filas:

            marcado.set(True)
            nota.set(producto["preferencia"])

    # Desmarcar todas las prendas

    def desmarcar():

        for producto, marcado, nota in filas:
            marcado.set(False)

    # Optimizar la compra

    def optimizar():

        try:
            presupuesto = int(entrada.get())

        except ValueError:

            messagebox.showerror(
                "Error",
                "Introduce un presupuesto en euros enteros."
            )
            return

        if presupuesto <= 0:

            messagebox.showwarning(
                "Presupuesto incorrecto",
                "Introduce un importe mayor que cero."
            )
            return

        elegidos = []

        for producto, marcado, nota in filas:

            if marcado.get():

                copia = producto.copy()
                copia["preferencia"] = nota.get()

                elegidos.append(copia)

        if not elegidos:

            messagebox.showwarning(
                "Wishlist vacía",
                "Selecciona al menos una prenda."
            )
            return

        if all(p["precio_rebajado"] > presupuesto for p in elegidos):

            messagebox.showinfo(
                "Presupuesto insuficiente",
                "Ninguna prenda cabe en el presupuesto."
            )
            return

        # Ejecutamos los dos algoritmos

        greedy = medir(voraz, elegidos, presupuesto)
        exacto = medir(backtracking, elegidos, presupuesto)

        mostrar_resultados(ventana, presupuesto, greedy, exacto)

    # Titulo y subtitulo

    tk.Label(ventana, text="ahora o nunca.",
             font=("Georgia", 36, "bold italic"),
             bg=CREMA, fg=BURDEOS).pack(pady=(25, 5))

    tk.Label(ventana, text="Menos dudas, mejores compras.",
             font=("Georgia", 13, "italic"),
             bg=CREMA, fg=TEXTO).pack(pady=(0, 20))

    # Presupuesto

    panel = tk.Frame(ventana, bg=ROSA_CLARO)
    panel.pack(fill="x", padx=50, pady=10)

    tk.Label(panel, text="Mi presupuesto",
             font=("Segoe UI", 13, "bold"),
             bg=ROSA_CLARO, fg=BURDEOS).pack(
                 side="left", padx=25, pady=15)

    tk.Entry(panel, textvariable=entrada,
             font=("Segoe UI", 13), width=10,
             justify="center", relief="flat",
             fg=TEXTO).pack(side="left", padx=5, ipady=5)

    tk.Label(panel, text="€", font=("Segoe UI", 13),
             bg=ROSA_CLARO, fg=BURDEOS).pack(side="left", padx=5)

    # Botones de la barra superior

    botones = [
        ("Restablecer", restablecer),
        ("Desmarcar todo", desmarcar)
    ]

    for texto, accion in botones:

        tk.Button(panel, text=texto, command=accion,
                  font=("Segoe UI", 10, "bold"),
                  bg=ROSA, fg=BURDEOS,
                  activebackground=BURDEOS,
                  activeforeground=BLANCO,
                  relief="flat", cursor="hand2",
                  padx=18, pady=6).pack(side="right", padx=12)

    # Boton para optimizar la compra

    tk.Button(ventana, text="Optimizar mi compra",
              command=optimizar, font=("Segoe UI", 13, "bold"),
              bg=BURDEOS, fg=BLANCO,
              activebackground=ROSA, activeforeground=BURDEOS,
              relief="flat", cursor="hand2",
              padx=40, pady=12).pack(side="bottom", pady=20)

    # Wishlist

    tk.Label(ventana, text="Mi wishlist",
             font=("Georgia", 19, "bold italic"),
             bg=CREMA, fg=BURDEOS).pack(
                 anchor="w", padx=50, pady=(12, 3))

    ayuda = "Selecciona tus prendas favoritas y valóralas del 1 al 10 según cuánto te gusten."

    tk.Label(ventana, text=ayuda,
             font=("Segoe UI", 10, "italic"),
             bg=CREMA, fg=TEXTO).pack(
                 anchor="w", padx=50, pady=(0, 10))

    filas = crear_catalogo(ventana)

    ventana.mainloop()


if __name__ == "__main__":
    iniciar_aplicacion()