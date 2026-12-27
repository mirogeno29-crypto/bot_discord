import sqlite3

class BaseDatos:

    def __init__(self):
        self.conexion = sqlite3.connect("bot.db")
        self.cursor = self.conexion.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS bot (
                id INTEGER PRIMARY KEY,
                Minutos INTEGER,
                Razon TEXT,
                Fecha TEXT
            )
        """)

        self.conexion.commit()

    def guardar_informacion(self, minutos, razon, fecha):
        self.cursor.execute("""
            INSERT INTO bot (Minutos, Razon, Fecha)
            VALUES (?, ?, ?)
        """, (minutos, razon, fecha))

        self.conexion.commit()

    def retorna_lista(self):
        self.cursor.execute("SELECT * FROM bot")
        resultado = self.cursor.fetchall()
        return resultado

    def eliminar_registro(self, articulo):
        self.cursor.execute("""
            DELETE FROM bot
            WHERE id = ?
        """, (articulo,))

        self.conexion.commit()

    def eliminar_todos(self):
        self.cursor.execute("DELETE FROM bot")
        self.conexion.commit()

    def mostrar_ultimos(self, numero):
        self.cursor.execute(
            "SELECT * FROM bot ORDER BY id DESC LIMIT ?", (numero,)
        )
        resultado = self.cursor.fetchall()
        return resultado

    def mostrar_primeros(self, numero):
        self.cursor.execute(
            "SELECT * FROM bot ORDER BY id ASC LIMIT ?", (numero,)
        )
        resultado = self.cursor.fetchall()
        return resultado
