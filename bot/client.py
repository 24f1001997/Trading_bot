import os
from dotenv import load_dotenv
from binance.client import Client
from loguru import logger

def get_binance_client() -> Client:
    """Initialize and return the Binance client configured for the Futures Testnet."""
    # Load environment variables from .env file
    load_dotenv()
    
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        logger.error("BINANCE_API_KEY or BINANCE_API_SECRET is missing from the environment.")
        raise ValueError("Missing Binance API credentials.")

    try:
        # Initialize the client with testnet=True for Futures
        client = Client(api_key, api_secret, testnet=True)
        # Explicitly set the base URL for the Futures Testnet
        client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
        logger.debug("Binance client successfully initialized for the Futures Testnet.")
        return client
    except Exception as e:
        logger.error(f"Failed to initialize Binance Client: {e}")
        raise

def check_connection(client: Client) -> bool:
    """Check connectivity to the Binance Futures Testnet."""
    try:
        # Call the futures ping endpoint
        client.futures_ping()
        logger.info("Successfully connected to Binance Futures Testnet.")
        return True
    except Exception as e:
        logger.error(f"Failed to connect to Binance Futures Testnet: {e}")
        return False
