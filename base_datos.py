import sqlite3


conexion = sqlite3.connect("bot.db") 

print(sqlite3.sqlite_version)

cursor = conexion.cursor()


cursor.execute("""
   CREATE TABLE IF NOT EXISTS bot (
    id INTEGER PRIMARY KEY,
    Minutos INTEGER,
    Razon TEXT,
    Fecha TEXT
   )
  """) 

def guardar_imformacion_base_datos(minutos, Razon, Fecha):
    cursor.execute("""
        INSERT INTO bot (minutos, Razon, Fecha)
        VALUES (?, ?, ?)
    """, (minutos, Razon, Fecha))

    conexion.commit()
    
def retorna_lista_base_datos():
    
    cursor.execute("SELECT * FROM bot")
    
    resultado = cursor.fetchall()
    
    return resultado
       
def eliminar_registro(articulo):
    cursor.execute("""
        DELETE FROM bot
        WHERE id = ?
    """, (articulo,))

    
    conexion.commit()

def eliminar_todos_los_registros():
    cursor.execute("DELETE FROM bot")
    conexion.commit()
    
    
def Mostrar_ultimos_registros(numero):
    cursor.execute("SELECT * FROM bot ORDER BY id DESC LIMIT ?", (numero,))
    resultado = cursor.fetchall()
    return resultado

def Mostrar_primeros_registros(numero):
    cursor.execute("SELECT * FROM bot ORDER BY id ASC LIMIT ?", (numero,))
    resultado = cursor.fetchall()
    return resultado