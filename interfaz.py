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


# Funcion para restablecer los valores iniciales

def restablecer():

    entrada_presupuesto.delete(0, tk.END)
    entrada_presupuesto.insert(0, "200")

    for i in range(len(productos)):
        casillas[i].set(True)
        preferencias[i].set(str(productos[i]["preferencia"]))


# Funcion para ejecutar los algoritmos

def optimizar():

    # Comprobamos que el presupuesto sea valido

    try:
        presupuesto = int(entrada_presupuesto.get())

        if presupuesto <= 0:
            messagebox.showwarning(
                "Presupuesto incorrecto",
                "Introduce un presupuesto mayor que cero."
            )
            return

    except ValueError:
        messagebox.showerror(
            "Error",
            "Introduce un presupuesto en euros enteros."
        )
        return

    # Guardamos las prendas seleccionadas

    elegidos = []

    for i in range(len(productos)):

        if casillas[i].get():

            producto = productos[i].copy()

            producto["preferencia"] = int(preferencias[i].get())

            elegidos.append(producto)

    # Comprobamos que haya productos seleccionados

    if len(elegidos) == 0:

        messagebox.showwarning(
            "Wishlist vacía",
            "Selecciona al menos una prenda."
        )
        return

    # Ejecutamos el algoritmo voraz

    inicio = time.perf_counter()

    seleccion_v, gasto_v, satisfaccion_v = voraz(
        elegidos, presupuesto
    )

    fin = time.perf_counter()

    tiempo_v = (fin - inicio) * 1000

    # Ejecutamos Backtracking

    inicio = time.perf_counter()

    seleccion_b, gasto_b, satisfaccion_b = backtracking(
        elegidos, presupuesto
    )

    fin = time.perf_counter()

    tiempo_b = (fin - inicio) * 1000

    # Comprobamos si podemos comprar alguna prenda

    if len(seleccion_b) == 0:

        messagebox.showinfo(
            "Presupuesto insuficiente",
            "No puedes comprar ninguna de las prendas seleccionadas."
        )
        return

    # Creamos la ventana de resultados

    resultados = tk.Toplevel(ventana)

    resultados.title("Resultados de mi compra")
    resultados.geometry("950x680")
    resultados.configure(bg=CREMA)

    tk.Label(
        resultados,
        text="Tu compra ideal.",
        font=("Georgia", 28, "bold italic"),
        bg=CREMA,
        fg=BURDEOS
    ).pack(pady=(25, 5))

    tk.Label(
        resultados,
        text="Presupuesto disponible: " + str(presupuesto) + " €",
        font=("Segoe UI", 13),
        bg=CREMA,
        fg=TEXTO
    ).pack(pady=(0, 15))

    # Contenedor de las dos tarjetas

    contenedor = tk.Frame(resultados, bg=CREMA)

    contenedor.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=10
    )

    contenedor.columnconfigure(0, weight=1, uniform="tarjetas")
    contenedor.columnconfigure(1, weight=1, uniform="tarjetas")
    contenedor.rowconfigure(0, weight=1)

    # Tarjeta del algoritmo voraz

    crear_tarjeta(
        contenedor,
        0,
        "Greedy",
        seleccion_v,
        gasto_v,
        satisfaccion_v,
        presupuesto,
        tiempo_v
    )

    # Tarjeta de Backtracking

    crear_tarjeta(
        contenedor,
        1,
        "Backtracking",
        seleccion_b,
        gasto_b,
        satisfaccion_b,
        presupuesto,
        tiempo_b
    )

    # Comparacion de los resultados

    diferencia = satisfaccion_b - satisfaccion_v

    if diferencia > 0:

        mensaje = (
            "Backtracking consigue "
            + str(diferencia)
            + " puntos más de satisfacción."
        )

    elif gasto_b < gasto_v:

        mensaje = (
            "Misma satisfacción, pero Backtracking ahorra "
            + str(gasto_v - gasto_b)
            + " €."
        )

    else:

        mensaje = "Ambos algoritmos consiguen la misma satisfacción y gasto."

    tk.Label(
        resultados,
        text=mensaje,
        font=("Segoe UI", 11, "bold"),
        bg=CREMA,
        fg=BURDEOS
    ).pack(pady=10)

    # Boton para cerrar los resultados

    tk.Button(
        resultados,
        text="Volver a mi wishlist",
        font=("Segoe UI", 11, "bold"),
        bg=BURDEOS,
        fg=BLANCO,
        activebackground=ROSA,
        activeforeground=BURDEOS,
        relief="flat",
        cursor="hand2",
        padx=25,
        pady=10,
        command=resultados.destroy
    ).pack(pady=(5, 20))


# Funcion para crear las tarjetas de resultados

def crear_tarjeta(contenedor, columna, nombre, seleccion,
                  gasto, satisfaccion, presupuesto, tiempo):

    tarjeta = tk.Frame(
        contenedor,
        bg=BLANCO,
        highlightbackground=ROSA,
        highlightthickness=1
    )

    tarjeta.grid(
        row=0,
        column=columna,
        padx=10,
        sticky="nsew"
    )

    # Nombre del algoritmo

    tk.Label(
        tarjeta,
        text=nombre,
        font=("Georgia", 19, "bold italic"),
        bg=ROSA,
        fg=BURDEOS
    ).pack(fill="x", ipady=12)

    # Lista de prendas seleccionadas

    frame_lista = tk.Frame(tarjeta, bg=BLANCO)

    frame_lista.pack(
        fill="both",
        expand=True,
        padx=15,
        pady=12
    )

    lista = tk.Listbox(
        frame_lista,
        font=("Segoe UI", 10),
        bg=BLANCO,
        fg=TEXTO,
        relief="flat",
        highlightthickness=0,
        selectbackground=ROSA_CLARO,
        selectforeground=BURDEOS,
        height=7
    )

    barra_lista = tk.Scrollbar(
        frame_lista,
        command=lista.yview
    )

    lista.configure(yscrollcommand=barra_lista.set)

    barra_lista.pack(side="right", fill="y")
    lista.pack(side="left", fill="both", expand=True)

    # Calculamos el ahorro total

    ahorro = 0

    for producto in seleccion:

        ahorro += (
            producto["precio_original"]
            - producto["precio_rebajado"]
        )

        texto = (
            producto["nombre"]
            + " - "
            + producto["tienda"]
            + " - "
            + str(producto["precio_rebajado"])
            + " €"
        )

        lista.insert(tk.END, texto)

    # Resumen de la compra

    resumen = tk.Frame(tarjeta, bg=ROSA_CLARO)

    resumen.pack(fill="x", padx=15, pady=(0, 15))

    datos = [
        ("Prendas seleccionadas", len(seleccion)),
        ("Dinero gastado", str(gasto) + " €"),
        ("Dinero restante", str(presupuesto - gasto) + " €"),
        ("Ahorro en rebajas", str(ahorro) + " €"),
        ("Satisfacción total", str(satisfaccion) + " puntos"),
        ("Tiempo de ejecución", str(round(tiempo, 5)) + " ms")
    ]

    for etiqueta, valor in datos:

        fila = tk.Frame(resumen, bg=ROSA_CLARO)

        fila.pack(fill="x", padx=12, pady=4)

        tk.Label(
            fila,
            text=etiqueta,
            font=("Segoe UI", 10),
            bg=ROSA_CLARO,
            fg=TEXTO
        ).pack(side="left")

        tk.Label(
            fila,
            text=valor,
            font=("Segoe UI", 10, "bold"),
            bg=ROSA_CLARO,
            fg=BURDEOS
        ).pack(side="right")


# Creacion de la ventana principal

ventana = tk.Tk()

ventana.title("ahora o nunca.")
ventana.geometry("1000x750")
ventana.configure(bg=CREMA)


# Titulo de la aplicacion

titulo = tk.Label(
    ventana,
    text="ahora o nunca.",
    font=("Georgia", 36, "bold italic"),
    bg=CREMA,
    fg=BURDEOS
)

titulo.pack(pady=(25, 5))


# Subtitulo

subtitulo = tk.Label(
    ventana,
    text="Menos dudas, mejores compras.",
    font=("Georgia", 13, "italic"),
    bg=CREMA,
    fg=TEXTO
)

subtitulo.pack(pady=(0, 20))


# Contenedor del presupuesto

frame_presupuesto = tk.Frame(ventana, bg=ROSA_CLARO)

frame_presupuesto.pack(fill="x", padx=50, pady=10)


# Texto del presupuesto

etiqueta_presupuesto = tk.Label(
    frame_presupuesto,
    text="Mi presupuesto",
    font=("Segoe UI", 13, "bold"),
    bg=ROSA_CLARO,
    fg=BURDEOS
)

etiqueta_presupuesto.pack(side="left", padx=25, pady=15)


# Campo para introducir el presupuesto

entrada_presupuesto = tk.Entry(
    frame_presupuesto,
    font=("Segoe UI", 13),
    width=10,
    justify="center",
    bg=BLANCO,
    fg=TEXTO,
    relief="flat"
)

entrada_presupuesto.pack(side="left", padx=5, ipady=5)
entrada_presupuesto.insert(0, "200")


# Simbolo del euro

euro = tk.Label(
    frame_presupuesto,
    text="€",
    font=("Segoe UI", 13),
    bg=ROSA_CLARO,
    fg=BURDEOS
)

euro.pack(side="left", padx=5)


# Boton para restablecer los valores

boton_restablecer = tk.Button(
    frame_presupuesto,
    text="Restablecer",
    font=("Segoe UI", 10, "bold"),
    bg=ROSA,
    fg=BURDEOS,
    activebackground=BURDEOS,
    activeforeground=BLANCO,
    relief="flat",
    cursor="hand2",
    padx=18,
    pady=6,
    command=restablecer
)

boton_restablecer.pack(side="right", padx=20)


# Boton para optimizar la compra

boton_optimizar = tk.Button(
    ventana,
    text="Optimizar mi compra",
    font=("Segoe UI", 13, "bold"),
    bg=BURDEOS,
    fg=BLANCO,
    activebackground=ROSA,
    activeforeground=BURDEOS,
    relief="flat",
    cursor="hand2",
    padx=40,
    pady=12,
    command=optimizar
)

boton_optimizar.pack(side="bottom", pady=20)


# Titulo de la wishlist

titulo_wishlist = tk.Label(
    ventana,
    text="Mi wishlist",
    font=("Georgia", 19, "bold italic"),
    bg=CREMA,
    fg=BURDEOS
)

titulo_wishlist.pack(anchor="w", padx=50, pady=(12, 10))


# Contenedor del catalogo

frame_catalogo = tk.Frame(ventana, bg=CREMA)

frame_catalogo.pack(
    fill="both",
    expand=True,
    padx=50,
    pady=5
)


# Barra de desplazamiento

canvas = tk.Canvas(
    frame_catalogo,
    bg=CREMA,
    highlightthickness=0
)

barra = tk.Scrollbar(
    frame_catalogo,
    orient="vertical",
    command=canvas.yview
)

canvas.configure(yscrollcommand=barra.set)

barra.pack(side="right", fill="y")
canvas.pack(side="left", fill="both", expand=True)


# Tabla de productos

tabla = tk.Frame(canvas, bg=CREMA)

tabla_id = canvas.create_window(
    (0, 0),
    window=tabla,
    anchor="nw"
)


# Funciones para el desplazamiento

def actualizar_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))


def ajustar_ancho(event):
    canvas.itemconfig(tabla_id, width=event.width)


def mover_rueda(event):
    canvas.yview_scroll(-int(event.delta / 120), "units")


tabla.bind("<Configure>", actualizar_scroll)
canvas.bind("<Configure>", ajustar_ancho)
ventana.bind("<MouseWheel>", mover_rueda)


# Encabezados del catalogo

columnas = [
    "♡",
    "Prenda",
    "Marca",
    "Antes",
    "Ahora",
    "Descuento",
    "Preferencia"
]

for i in range(len(columnas)):

    tabla.columnconfigure(i, weight=1)

    tk.Label(
        tabla,
        text=columnas[i],
        font=("Segoe UI", 10, "bold"),
        bg=ROSA,
        fg=BURDEOS
    ).grid(row=0, column=i, sticky="nsew", ipady=10)


# Listas para guardar las elecciones del usuario

casillas = []
preferencias = []


# Creamos una fila para cada producto

for i, producto in enumerate(productos):

    fila = i + 1

    # Alternamos los colores

    if i % 2 == 0:
        color = BLANCO
    else:
        color = ROSA_CLARO

    # Casilla de seleccion

    seleccionado = tk.BooleanVar(value=True)
    casillas.append(seleccionado)

    tk.Checkbutton(
        tabla,
        variable=seleccionado,
        bg=color,
        activebackground=color
    ).grid(row=fila, column=0, sticky="nsew", ipady=7)

    # Nombre de la prenda

    tk.Label(
        tabla,
        text=producto["nombre"],
        font=("Segoe UI", 10),
        bg=color,
        fg=TEXTO
    ).grid(row=fila, column=1, sticky="nsew")

    # Marca

    tk.Label(
        tabla,
        text=producto["tienda"],
        font=("Segoe UI", 10),
        bg=color,
        fg=TEXTO
    ).grid(row=fila, column=2, sticky="nsew")

    # Precio original

    tk.Label(
        tabla,
        text=str(producto["precio_original"]) + " €",
        font=("Segoe UI", 10, "overstrike"),
        bg=color,
        fg="#8E8585"
    ).grid(row=fila, column=3, sticky="nsew")

    # Precio rebajado

    tk.Label(
        tabla,
        text=str(producto["precio_rebajado"]) + " €",
        font=("Segoe UI", 10, "bold"),
        bg=color,
        fg=BURDEOS
    ).grid(row=fila, column=4, sticky="nsew")

    # Porcentaje de descuento

    original = producto["precio_original"]
    rebajado = producto["precio_rebajado"]

    descuento = round((original - rebajado) / original * 100)

    tk.Label(
        tabla,
        text="-" + str(descuento) + "%",
        font=("Segoe UI", 10, "bold"),
        bg=color,
        fg=BURDEOS
    ).grid(row=fila, column=5, sticky="nsew")

    # Preferencias personales

    preferencia = tk.StringVar(value=str(producto["preferencia"]))
    preferencias.append(preferencia)

    contenedor = tk.Frame(tabla, bg=color)

    contenedor.grid(row=fila, column=6, sticky="nsew")

    tk.Spinbox(
        contenedor,
        from_=1,
        to=10,
        width=4,
        textvariable=preferencia,
        font=("Segoe UI", 10),
        justify="center",
        fg=BURDEOS,
        bg=BLANCO,
        buttonbackground=ROSA,
        relief="flat",
        state="readonly",
        readonlybackground=BLANCO
    ).pack(pady=8)


# Mantener la ventana abierta

ventana.mainloop()