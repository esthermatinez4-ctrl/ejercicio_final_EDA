import tkinter as tk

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


# Mantener la ventana abierta

ventana.mainloop()