import discord
from discord.ext import commands
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print("Bot is online!")
@bot.command()
async def hello(ctx):
    await ctx.send("Hello! Leave Management Bot is working.")
    

bot.run("MTQ3MjkwNDIxODY1MzQ5MTM5Mg.Gd8PPd.IQmBJ0KzILl8GM1TAQd67YIc1mqMBU4y5zY7C0")
