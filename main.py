import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Sistema de Inventario de Juegos")
root.geometry("800x600")


color_cuadro = "#A3A0A0"

frame_cuadro = tk.Frame(root, bg=color_cuadro, bd=2, relief="groove")
frame_cuadro.place(x=0, y=0, width=800, height=100)
#Escribir dentro de la gui
label_nombre = tk.Label(root, text="Nombre:")
label_nombre.grid(row=0, column=0, padx=10, pady=10, sticky="e") #sticky="e" alinea a la derecha

label_cantidad = tk.Label(root, text="Cantidad:")
label_cantidad.grid(row=0, column=2, padx=10, pady=10, sticky="e")

label_precio = tk.Label(root, text="Precio:")
label_precio.grid(row=1, column=0, padx=10, pady=10, sticky="e")

label_genero = tk.Label(root, text="Género:")
label_genero.place(x=250, y=53)

label_filtrado = tk.Label(root, text="Producto en inventario", height=2, font=("Arial", 16))
label_filtrado.place(x=82, y=100)

##Textfield en el gui
entry_nombre = tk.Entry(root, width=75)
entry_nombre.grid(row=0, column=1, padx=10, pady=10)

entry_cantidad = tk.Entry(root)
entry_cantidad.grid(row=0, column=3, padx=10, pady=10)

entry_precio = tk.Entry(root, width=20)
entry_precio.grid(row=1, column=1, padx=(10,10), pady=10, sticky="w") #sticky="w" alinea a la izquierda

entry_genero = tk.Entry(root, width=30)
entry_genero.place(x=320, y=53)

from funciones import agregar_producto,limpiar_campos, eliminar_producto, eliminar_seleccion, filtrar_tabla, cargar_productos

entry_filtrado = tk.Entry(root, width=100)
entry_filtrado.place(x=82, y=150)
entry_filtrado.bind("<KeyRelease>", lambda event: filtrar_tabla(entry_filtrado, tabla, event))

##botones
btn_agregar = tk.Button(
    root,
    text="Agregar",
    command=lambda: (agregar_producto(entry_nombre.get(), entry_cantidad.get(), entry_precio.get(), entry_genero.get(), tabla, entry_nombre, entry_cantidad, entry_precio, entry_genero),
                     limpiar_campos(entry_nombre, entry_cantidad, entry_precio, entry_genero)),
    bg="#4CAF50",
    fg="white"
)
btn_agregar.grid(row=1, column=2, padx=10, pady=10, sticky="w")

btn_eliminar = tk.Button(
    root,
    text="Eliminar",
    command=lambda: eliminar_seleccion(tabla),
    bg="#FF0000",
    fg="white"
)
btn_eliminar.grid(row=1, column=3, padx=10, pady=10, sticky="w")


from tkinter import ttk
##Tabla
columnas = ("Nombre", "Cantidad", "Precio", "Género")

tabla = ttk.Treeview(root, columns=columnas, show="headings", height=18)


for col in columnas:
    tabla.heading(col, text=col, anchor="center") 

tabla.column("Nombre", anchor="center", width=150)
tabla.column("Cantidad", anchor="center", width=150)
tabla.column("Precio", anchor="center", width=150)
tabla.column("Género", anchor="center", width=150)

tabla.place(x=82, y=200)
cargar_productos(tabla)

root.mainloop()
