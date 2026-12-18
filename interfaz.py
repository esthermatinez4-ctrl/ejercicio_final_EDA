import tkinter as tk
from productos import productos


# Colores de la aplicacion

CREMA = "#FCF9F5"
BURDEOS = "#722F46"
ROSA = "#E8C4CE"
ROSA_CLARO = "#FAEFF2"
TEXTO = "#403336"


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

subtitulo.pack(pady=(0, 25))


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
    bg="white",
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


# Titulo de la wishlist

titulo_wishlist = tk.Label(
    ventana,
    text="Mi wishlist",
    font=("Georgia", 19, "bold italic"),
    bg=CREMA,
    fg=BURDEOS
)

titulo_wishlist.pack(anchor="w", padx=50, pady=(15, 10))


# Contenedor del catalogo

frame_catalogo = tk.Frame(ventana, bg=CREMA)

frame_catalogo.pack(
    fill="both",
    expand=True,
    padx=50,
    pady=(5, 20)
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


# Actualizar el desplazamiento del catalogo

def actualizar_scroll(event):
    canvas.configure(scrollregion=canvas.bbox("all"))


def ajustar_ancho(event):
    canvas.itemconfig(tabla_id, width=event.width)


# Permitir el desplazamiento con la rueda del raton

def mover_rueda(event):
    canvas.yview_scroll(-int(event.delta / 120), "units")


tabla.bind("<Configure>", actualizar_scroll)
canvas.bind("<Configure>", ajustar_ancho)
ventana.bind("<MouseWheel>", mover_rueda)


# Encabezados de la tabla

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

    encabezado = tk.Label(
        tabla,
        text=columnas[i],
        font=("Segoe UI", 10, "bold"),
        bg=ROSA,
        fg=BURDEOS
    )

    encabezado.grid(
        row=0,
        column=i,
        sticky="nsew",
        ipady=10
    )


# Listas para guardar las elecciones del usuario

casillas = []
preferencias = []


# Creamos una fila para cada producto

for i, producto in enumerate(productos):

    fila = i + 1

    # Alternamos los colores de las filas

    if i % 2 == 0:
        color = "white"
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

    # Precio original tachado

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

    # Calculamos el porcentaje de descuento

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

    # Preferencia personal

    preferencia = tk.StringVar(value=str(producto["preferencia"]))
    preferencias.append(preferencia)

    contenedor = tk.Frame(tabla, bg=color)

    contenedor.grid(
        row=fila,
        column=6,
        sticky="nsew"
    )

    tk.Spinbox(
        contenedor,
        from_=1,
        to=10,
        width=4,
        textvariable=preferencia,
        font=("Segoe UI", 10),
        justify="center",
        fg=BURDEOS,
        bg="white",
        buttonbackground=ROSA,
        relief="flat",
        state="readonly",
        readonlybackground="white"
    ).pack(pady=8)


# Mantener la ventana abierta

ventana.mainloop()