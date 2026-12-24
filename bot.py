
import discord
from discord.ext import commands
import base_datos
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="¡", intents=intents)
@bot.event
async def on_ready():
    print("Bot conectado correctamente")

@bot.command()
async def Guardar(ctx, *, texto):
    Datos = [] 
    
    for parte in texto.split("---"):
        Datos.append(parte.strip())
    Minutos = Datos[0]
    razon = Datos[1]
    Fecha = Datos[2]
    base_datos.guardar_imformacion_base_datos(Minutos,razon,Fecha)
    
  
@bot.command()
async def Mostrar(ctx):
    base_de_datos = base_datos.retorna_lista_base_datos()
    mensaje = ""
    for i in base_de_datos:
        mensaje += f"\nnumero de articulo: {i[0]}\nMinutos: {i[1]} \nRazon: {i[2]} \nFecha: {i[3]}\n"
    await ctx.send(mensaje)

@bot.command()
async def Eliminar(ctx,*,texto):
    base_datos.eliminar_registro(int(texto))
 
@bot.command()
async def Reiniciar(ctx):
    base_datos.eliminar_todos_los_registros()

@bot.command()
async def Primeros(ctx,*,Texto):
   base_de_datos =  base_datos.Mostrar_primeros_registros(Texto)
   mensaje = ""
   for i in base_de_datos:
           mensaje += f"\nnumero de articulo: {i[0]}\nMinutos: {i[1]} \nRazon: {i[2]} \nFecha: {i[3]}\n"
   await ctx.send(mensaje)
   
@bot.command()
async def Ultimos(ctx,*,Texto):
   base_de_datos =  base_datos.Mostrar_ultimos_registros(Texto)
   mensaje = ""
   for i in base_de_datos:
           mensaje += f"\nnumero de articulo: {i[0]}\nMinutos: {i[1]} \nRazon: {i[2]} \nFecha: {i[3]}\n"
   await ctx.send(mensaje)

@bot.command()
async def Comandos(ctx):
    mensaje = """
    ¡Guardar
    Guarda un registro de avance siguiendo la siguiente siguiente estructura:
    
    Minutos
    ---
    Razon
    ---
    Fecha
    
    ¡Mostrar
    Muestra la lista de los registror hechos
    
    ¡Primeros
     muestra los primero registros usando como limite el numero que introduzcas
    
    ¡Ultimos 
     muestra los ultimos registros utilizando como limite el numero que introduzcas
    
    ¡Eliminar
    Elimina la base de datos escribiendo el numero del registro
    
    ¡Reiniciar
    Elimina todos los registros
    """
    
    await ctx.send(mensaje)

  
bot.run(TOKEN)