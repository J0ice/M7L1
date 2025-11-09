import discord
from model import get_class
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)
a = '''
Heres all commands vro:

!hello
!hehehe
!checkPic
!how_thicc_is_coreys_neck
'''

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}, type !cmd for showing all commands.')

@bot.command()
async def hello(ctx):
    await ctx.send(f"Sup im corey taylor's rubber duck")

@bot.command()
async def cmd(ctx):
    await ctx.send(a)

@bot.command()
async def hehehe(ctx, count_heh = 5):
    await ctx.send("HE" * count_heh + '😈😈😈😈')

@bot.command()
async def checkPic(ctx):
    # cek jika ada lampiran/attachments
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{attachment.filename}")
            await ctx.send(f"Corey Tayor's rubber duck has successfully saved your image in ./{attachment.filename} folder")
            await ctx.send(get_class(model_path='./keras_model.h5', labels_path='./labels.txt', image_path=f'./{attachment.filename}'))
    else:
        await ctx.send("You forgor to send a pic vro ???🥀")

@bot.command()
async def how_thicc_is_coreys_neck(ctx):
    await ctx.send(f"unbelievably THICC")

bot.run('')

