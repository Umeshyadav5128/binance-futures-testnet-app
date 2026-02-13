import os
from dotenv import load_dotenv

load_dotenv()

BINANCE_BASE_URL = "https://testnet.binancefuture.com"

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

if not API_KEY or not API_SECRET:
    raise ValueError("API credentials not set in environment variables.")
