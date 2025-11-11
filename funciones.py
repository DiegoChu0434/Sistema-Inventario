from tkinter import messagebox, END
from database import conectar

def agregar_producto(nombre, cantidad, precio, genero, tabla, entry_nombre, entry_cantidad, entry_precio, entry_genero):
    if not nombre or not cantidad or not precio:
        messagebox.showwarning("Atención", "Completa todos los campos antes de agregar.")
        return
    try:
        conn = conectar()
        cursor = conn.cursor()
        sql = "INSERT INTO productos (nombre, cantidad, precio, genero) VALUES (?, ?, ?, ?)"
        cursor.execute(sql, (nombre, cantidad, precio, genero))
        conn.commit()
        conn.close()
        tabla.insert("", "end", values=(nombre, cantidad, precio, genero))
        entry_nombre.delete(0, END)
        entry_cantidad.delete(0, END)
        entry_precio.delete(0, END)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo agregar el producto: {e}")

def eliminar_producto(nombre):
    conn = conectar()
    cursor = conn.cursor()
    sql = "DELETE FROM productos WHERE nombre = ?"
    cursor.execute(sql, (nombre,))
    conn.commit()
    filas_afectadas = cursor.rowcount
    conn.close()
    if filas_afectadas > 0:
        print(f"Producto '{nombre}' eliminado.")
    else:
        print(f"No se encontró el producto '{nombre}'.")

def eliminar_seleccion(tabla):
    seleccion = tabla.selection()
    if not seleccion:
        messagebox.showwarning("Atención", "Selecciona un producto para eliminar.")
        return
    item = tabla.item(seleccion)
    nombre = item['values'][0]
    respuesta = messagebox.askyesno("Confirmar", f"¿Eliminar el producto '{nombre}'?")
    if respuesta:
        eliminar_producto(nombre)
        tabla.delete(seleccion)



def limpiar_campos(*entries):
    for entry in entries:
        entry.delete(0, 'end')


def filtrar_tabla(entry_filtrado, tabla, event=None):
    filtro = entry_filtrado.get().lower()
    
    for item in tabla.get_children():
        tabla.delete(item)
    
    try:
        conn = conectar()
        cursor = conn.cursor()
        sql = "SELECT nombre, cantidad, precio, genero FROM productos WHERE LOWER(genero) LIKE ?"
        cursor.execute(sql, ('%' + filtro + '%',))
        resultados = cursor.fetchall()
        conn.close()
        
        for producto in resultados:
            nombre = producto[0]
            cantidad = str(producto[1])
            precio = f"S/{float(producto[2]):.2f}"
            genero = producto[3]
            tabla.insert("", "end", values=(nombre, cantidad, precio, genero))
        
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo filtrar: {e}")


def cargar_productos(tabla):
    """Carga todos los productos desde la base de datos al Treeview"""
    try:
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT nombre, cantidad, precio, genero FROM productos")
        resultados = cursor.fetchall()
        conn.close()

        for item in tabla.get_children():
            tabla.delete(item)

        for producto in resultados:
            nombre = producto[0]
            cantidad = str(producto[1])
            precio = f"S/{float(producto[2]):.2f}"
            genero = producto[3]
            tabla.insert("", "end", values=(nombre, cantidad, precio, genero))

    except Exception as e:
        messagebox.showerror("Error", f"No se pudieron cargar los productos: {e}")