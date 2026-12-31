import discord
from discord.ext import commands
from dotenv import load_dotenv
from base_datos import BaseDatos
import os

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")


class BotDiscord:

    def __init__(self):

        intents = discord.Intents.default()
        intents.message_content = True

        self.bot = commands.Bot(
            command_prefix="¡",
            intents=intents
        )
        self.canal = None
        self.base_datos = BaseDatos()
        self.registrar_comandos()
        self.id_canal = 1587206180042833991
        self.registrar_comandos()
    def comprobar_canal(self):
       if self.canal is None:
           return False
       return True
   
    async def mandar_mensaje_canal(self):
        
        base_de_datos = self.base_datos.mostrar_ultimos(1)
        mensaje = ""
        for i in base_de_datos:
         mensaje += f"\nNumero de articulo: {i[0]}\nMinutos: {i[1]}\nRazon: {i[2]}\nFecha: {i[3]}\n"
        await self.canal.send(mensaje)
        
    def registrar_comandos(self):

        @self.bot.event
        async def on_ready():
            print("Bot conectado correctamente")
            self.canal = self.bot.get_channel(self.id_canal)
            print(self.canal)
        
            
        @self.bot.command()
        async def Guardar(ctx, *, texto):
            Datos = []

            for parte in texto.split("---"):
                Datos.append(parte.strip())

            Minutos = Datos[0]
            razon = Datos[1]
            Fecha = Datos[2]

            self.base_datos.guardar_informacion(
                Minutos, razon, Fecha
            )
            if self.comprobar_canal():
                await self.mandar_mensaje_canal()
                
            await ctx.send("Registro guardado correctamente")

        @self.bot.command()
        async def Mostrar(ctx):
            base_de_datos = self.base_datos.retorna_lista()

            mensaje = ""

            for i in base_de_datos:
                mensaje += f"\nNumero de articulo: {i[0]}\nMinutos: {i[1]}\nRazon: {i[2]}\nFecha: {i[3]}\n"

            await ctx.send(mensaje if mensaje else "No hay registros.")

        @self.bot.command()
        async def Eliminar(ctx, *, texto):
            self.base_datos.eliminar_registro(int(texto))
            await ctx.send("Registro eliminado.")

        @self.bot.command()
        async def Reiniciar(ctx):
            self.base_datos.eliminar_todos()
            await ctx.send("Base de datos reiniciada.")

        @self.bot.command()
        async def Primeros(ctx, *, Texto):
            base_de_datos = self.base_datos.mostrar_primeros(int(Texto))

            mensaje = ""

            for i in base_de_datos:
                mensaje += f"\nNumero de articulo: {i[0]}\nMinutos: {i[1]}\nRazon: {i[2]}\nFecha: {i[3]}\n"

            await ctx.send(mensaje if mensaje else "No hay registros.")

        @self.bot.command()
        async def Ultimos(ctx, *, Texto):
            base_de_datos = self.base_datos.mostrar_ultimos(int(Texto))

            mensaje = ""

            for i in base_de_datos:
                mensaje += f"\nNumero de articulo: {i[0]}\nMinutos: {i[1]}\nRazon: {i[2]}\nFecha: {i[3]}\n"

            await ctx.send(mensaje if mensaje else "No hay registros.")

        @self.bot.command()
        async def Comandos(ctx):
            mensaje = """
¡Guardar
Guarda un registro siguiendo esta estructura:

Minutos
---
Razon
---
Fecha

¡Mostrar
Muestra todos los registros.

¡Primeros
Muestra los primeros registros según el límite indicado.

¡Ultimos
Muestra los últimos registros según el límite indicado.

¡Eliminar
Elimina un registro indicando su número.

¡Reiniciar
Elimina todos los registros.
"""
            await ctx.send(mensaje)

    def iniciar(self):
        self.bot.run(TOKEN)


bot = BotDiscord()
bot.iniciar()
