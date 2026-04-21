import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_client():
    client = Client(
        api_key=os.getenv("API_KEY"),
        api_secret=os.getenv("API_SECRET")
    )
    print("API KEY:", os.getenv("API_KEY"))
    print("SECRET:", os.getenv("API_SECRET"))

    # IMPORTANT: switch to testnet
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client