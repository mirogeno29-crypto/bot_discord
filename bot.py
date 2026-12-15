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
async def informacion(ctx, *, texto):
    Datos = [] 
    
    for parte in texto.split("---"):
        Datos.append(parte.strip())
    Minutos = Datos[0]
    razon = Datos[1]
    Fecha = Datos[2]
    base_datos.guardar_imformacion_base_datos(Minutos,razon,Fecha)
    base_datos.imprimir_base_datos()
    

   
bot.run(TOKEN)