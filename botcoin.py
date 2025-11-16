import os
import discord
import requests
from dotenv import load_dotenv

# Carrega o token do .env
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

def get_btc_price():
    """
    Pega o preço atual do BTC em USD e BRL usando a API CoinGecko.
    """
    url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,brl"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        price_usd = data['bitcoin']['usd']
        price_brl = data['bitcoin']['brl']
        return price_usd, price_brl
    else:
        return None, None

@client.event
async def on_ready():
    print(f'Bot conectado como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if "botcoin qual o preço do btc agora" in message.content.lower():
        price_usd, price_brl = get_btc_price()
        if price_usd and price_brl:
            await message.channel.send(
                f"💰 O preço atual do Bitcoin é:\n"
                f"• **${price_usd:,} USD**\n"
                f"• **R${price_brl:,} BRL**\n"
                "Bora investir com sabedoria! 🚀"
            )
        else:
            await message.channel.send("Ops! Não consegui pegar o preço do BTC agora 😅")

client.run(TOKEN)
