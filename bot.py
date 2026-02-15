import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")

@bot.event
async def on_member_join(member):
    canal = discord.utils.get(member.guild.text_channels, name="bienvenida-galletuqui")
    
    if canal:
        await canal.send(
            f"""🍪🧡 ¡Bienvenid@ {member.mention} a la Confitería de Neru! ✨

Qué alegría que llegaste a la comunidad de Sobreviviendo bajo una etiqueta 💙
Lee las reglas para que todo sea respetuoso y divertido sipi~

¡Toma una galleta calentita y ponte cómodo! 🍪💕"""
        )

bot.run("tu_token")