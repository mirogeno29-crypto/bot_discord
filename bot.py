# Token: MTU3OTkwNDI1ODkwNjY2MTA3Nw.G5GDQZ.R_xNMAz1GNeoOqCddt-3omvJe9jXRBFqfHwuC4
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
    base_datos.imprimir_base_datos()
  
@bot.command()
async def mostrar(ctx):
    base_de_datos = base_datos.retorna_lista_base_datos()
    mensaje = ""
    for i in base_de_datos:
        mensaje += f"\nnumero de articulo: {i[0]}\nMinutos: {i[1]} \nRazon: {i[2]} \nFecha: {i[3]}\n"
    await ctx.send(mensaje)

@bot.command()
async def eliminar(ctx,*,texto):
    base_datos.eliminar_registro(int(texto))
    
   
bot.run(TOKEN)