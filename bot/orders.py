import requests
from binance.exceptions import BinanceAPIException
from loguru import logger
from bot.client import get_binance_client
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)

def place_futures_order(
    symbol: str, 
    side: str, 
    order_type: str, 
    quantity: float, 
    price: float = None, 
    stop_price: float = None
) -> dict:
    """
    Validate inputs and place an order on the Binance Futures Testnet.
    
    Returns a dictionary with essential order details:
        - orderId
        - status
        - executedQty
        - avgPrice
    """
    # 1. Validation
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    
    # We validate price if it's required by the order type
    price = validate_price(order_type, price)

    if order_type == "STOP_MARKET":
        if stop_price is None:
            raise ValueError("A stop_price must be provided for a 'STOP_MARKET' order.")
        try:
            stop_price = float(stop_price)
            if stop_price <= 0:
                raise ValueError(f"Invalid stop_price: {stop_price}. Must be strictly greater than 0.")
        except (ValueError, TypeError):
            raise ValueError("stop_price must be a valid number.")

    logger.debug(
        f"Order validation passed. Symbol: {symbol}, Side: {side}, Type: {order_type}, "
        f"Qty: {quantity}, Price: {price}, StopPrice: {stop_price}"
    )

    # 2. Get the initialized client
    try:
        client = get_binance_client()
    except Exception as e:
        raise RuntimeError(f"Failed to initialize Binance Client: {e}")

    # 3. Prepare parameters for the API call
    order_params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'quantity': quantity,
    }

    if order_type == "LIMIT":
        order_params['timeInForce'] = 'GTC'
        order_params['price'] = price
    elif order_type == "STOP_MARKET":
        order_params['stopPrice'] = stop_price

    # 4. Execute the API Call with Error Handling
    try:
        logger.info(f"Sending order request to Binance: {order_params}")
        response = client.futures_create_order(**order_params)
        
        # 5. Extract and return requested data
        result = {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice", "N/A"),
        }
        logger.info(f"Order successfully placed. Result: {result}")
        return result

    except BinanceAPIException as e:
        # Log the full error to the file securely
        logger.error(f"BinanceAPIException while placing order: {e.status_code} - {e.message}")
        # Raise a concise error for the CLI layer
        raise ValueError(f"Binance API rejected the order: {e.message}")
        
    except requests.exceptions.RequestException as e:
        # Catch network-related issues
        logger.error(f"Network error while communicating with Binance: {e}")
        raise RuntimeError("Network error occurred while contacting Binance.")
        
    except Exception as e:
        logger.error(f"Unexpected error while placing order: {e}")
        raise RuntimeError("An unexpected error occurred while placing the order.")
