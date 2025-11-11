import pyodbc

def conectar():
    try:
        conn = pyodbc.connect(
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=DIEGOCHU;' 
            'DATABASE=Inventario_db;'
            'Trusted_Connection=yes;'  
        )             

        print("✅ Conexión exitosa a SQL Server")
        return conn
    except Exception as e:
        print("❌ Error al conectar:", e)
        return None
