import tkinter as tk
from tkinter import messagebox, scrolledtext
import os

# ================= FUNCIONES =================
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad = tbEdad.get().strip()
    estatura = tbEstatura.get().strip()
    telefono = tbTelefono.get().strip()

    if var_genero.get() == 1:
        genero = "Masculino"
    elif var_genero.get() == 2:
        genero = "Femenino"
    else:
        genero = "No especificado"

    # Validacion simple
    if not nombres or not apellidos or not edad or not estatura or not telefono:
        messagebox.showerror("Error", "Por favor complete todos los campos.")
        return

    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad}\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}\n"
        "-----------------------------\n"
    )

    with open("302024Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos)

    messagebox.showinfo("Guardado", "Los datos han sido guardados exitosamente.\n\n" + datos)
    limpiar_campos()

def ver_registros():
    if not os.path.exists("302024Datos.txt"):
        messagebox.showinfo("Sin registros", "Aun no hay datos guardados.")
        return
    
    ventana_registros = tk.Toplevel(ventana)
    ventana_registros.title("Registros guardados")
    ventana_registros.geometry("450x300")
    ventana_registros.configure(bg="#f9f9f9")

    text_area = scrolledtext.ScrolledText(
        ventana_registros, wrap=tk.WORD, width=50, height=15, font=("Segoe UI", 10)
    )
    text_area.pack(padx=10, pady=10, fill="both", expand=True)

    with open("302024Datos.txt", "r", encoding="utf-8") as archivo:
        contenido = archivo.read()
        text_area.insert(tk.END, contenido)

    text_area.config(state="disabled")  # Solo lectura


# ================= INTERFAZ =================
ventana = tk.Tk()
ventana.geometry("520x420")
ventana.title("Formulario de Datos Personales")
ventana.configure(bg="#f4f4f9")  # Fondo minimalista

var_genero = tk.IntVar()

# Fuente general
fuente = ("Segoe UI", 11)

# Estilo Labels
label_opts = {"bg": "#f4f4f9", "font": fuente, "anchor": "e"}

# ===== Campos =====
lbNombre = tk.Label(ventana, text="Nombres:", **label_opts)
lbNombre.grid(row=0, column=0, padx=10, pady=5, sticky="e")
tbNombre = tk.Entry(ventana, justify="center", font=fuente, width=25, relief="flat", bd=2)
tbNombre.grid(row=0, column=1, padx=10, pady=5)

lbApellidos = tk.Label(ventana, text="Apellidos:", **label_opts)
lbApellidos.grid(row=1, column=0, padx=10, pady=5, sticky="e")
tbApellidos = tk.Entry(ventana, justify="center", font=fuente, width=25, relief="flat", bd=2)
tbApellidos.grid(row=1, column=1, padx=10, pady=5)

lbTelefono = tk.Label(ventana, text="Telefono:", **label_opts)
lbTelefono.grid(row=2, column=0, padx=10, pady=5, sticky="e")
tbTelefono = tk.Entry(ventana, justify="center", font=fuente, width=25, relief="flat", bd=2)
tbTelefono.grid(row=2, column=1, padx=10, pady=5)

lbEdad = tk.Label(ventana, text="Edad:", **label_opts)
lbEdad.grid(row=3, column=0, padx=10, pady=5, sticky="e")
tbEdad = tk.Entry(ventana, justify="center", font=fuente, width=25, relief="flat", bd=2)
tbEdad.grid(row=3, column=1, padx=10, pady=5)

lbEstatura = tk.Label(ventana, text="Estatura (m):", **label_opts)
lbEstatura.grid(row=4, column=0, padx=10, pady=5, sticky="e")
tbEstatura = tk.Entry(ventana, justify="center", font=fuente, width=25, relief="flat", bd=2)
tbEstatura.grid(row=4, column=1, padx=10, pady=5)

lbGenero = tk.Label(ventana, text="Genero:", **label_opts)
lbGenero.grid(row=5, column=0, padx=10, pady=5, sticky="e")

rbHombre = tk.Radiobutton(ventana, text="Masculino", variable=var_genero, value=1, bg="#f4f4f9", font=fuente)
rbHombre.grid(row=5, column=1, sticky="w")
rbMujer = tk.Radiobutton(ventana, text="Femenino", variable=var_genero, value=2, bg="#f4f4f9", font=fuente)
rbMujer.grid(row=6, column=1, sticky="w")

# ===== Opciones de botones (sin bg) =====
btn_opts = {
    "width": 20,
    "font": ("Segoe UI", 10, "bold"),
    "relief": "flat",
    "bd": 0,
    "fg": "white"
}

# Boton Guardar (verde)
btnGuardar = tk.Button(
    ventana, text="Guardar valores", command=guardar_valores,
    **btn_opts, bg="#4CAF50", activebackground="#45a049"
)
btnGuardar.grid(row=7, column=0, pady=15, columnspan=2)

# Boton Borrar (rojo)
btnBorrar = tk.Button(
    ventana, text="Borrar valores", command=borrar_fun,
    **btn_opts, bg="#f44336", activebackground="#e53935"
)
btnBorrar.grid(row=8, column=0, pady=5, columnspan=2)

# Boton Ver (azul)
btnVer = tk.Button(
    ventana, text="Ver registros", command=ver_registros,
    **btn_opts, bg="#2196F3", activebackground="#1e88e5"
)
btnVer.grid(row=9, column=0, pady=5, columnspan=2)

ventana.mainloop()
