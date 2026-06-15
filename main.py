import random
import discord
from discord.ext import commands
import os 
import requests
import uuid
from model import detect_quality

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hej, jeg är en bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def joined(ctx, member: discord.Member):
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def meme(ctx):
    image=random.choices(os.listdir('discord/images'))[0]
    print(image)
    with open(f'discord/images/{image}', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)  

def get_duck_image_url():    
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command()
async def duck(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def upload(ctx):
    # Check if the message has any attachments
    if ctx.message.attachments:
        attachment = ctx.message.attachments[0]  # Take the first attachment

        # Build a unique filename to avoid overwriting previous uploads
        file_extension = os.path.splitext(attachment.filename)[1]  # e.g. ".png"
        unique_filename = f"{uuid.uuid4()}{file_extension}"
        save_path = os.path.join('img', unique_filename)

        # Download the image using the attachment URL and save it
        image_data = requests.get(attachment.url).content
        with open(save_path, 'wb') as f:
            f.write(image_data)

        await ctx.send(detect_quality(image=f"./img/{attachment.filename}", model='./keras_model.h5', labels='labels.txt'))
    else:
        await ctx.send('No image found in your message. Please attach an image and try again.')

bot.run("TOKEN")