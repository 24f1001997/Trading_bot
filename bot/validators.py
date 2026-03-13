from typing import Optional

def validate_symbol(symbol: str) -> str:
    """Validate and format the trading symbol."""
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string.")
    
    symbol = symbol.strip().upper()
    if not symbol:
        raise ValueError("Symbol cannot be empty or only whitespace.")
    
    return symbol

def validate_side(side: str) -> str:
    """Validate the order side (BUY or SELL)."""
    if not side or not isinstance(side, str):
        raise ValueError("Side must be a string.")
        
    side = side.strip().upper()
    if side not in ("BUY", "SELL"):
        raise ValueError(f"Invalid side: '{side}'. Must be exactly 'BUY' or 'SELL'.")
    
    return side

def validate_order_type(order_type: str) -> str:
    """Validate the order type."""
    if not order_type or not isinstance(order_type, str):
        raise ValueError("Order type must be a string.")
        
    order_type = order_type.strip().upper()
    if order_type not in ("MARKET", "LIMIT", "STOP_MARKET"):
        raise ValueError(f"Invalid order type: '{order_type}'. Must be exactly 'MARKET', 'LIMIT', or 'STOP_MARKET'.")
    
    return order_type

def validate_quantity(qty: float) -> float:
    """Validate the order quantity."""
    try:
        qty = float(qty)
    except (ValueError, TypeError):
        raise ValueError("Quantity must be a valid number.")
        
    if qty <= 0:
        raise ValueError(f"Invalid quantity: {qty}. Must be strictly greater than 0.")
        
    return qty

def validate_price(order_type: str, price: Optional[float] = None) -> Optional[float]:
    """Validate the order price based on the given order type."""
    # Ensure order type is validated first
    order_type = validate_order_type(order_type)
    
    if order_type in ("LIMIT", "STOP_MARKET"):
        if price is None:
            raise ValueError(f"A price must be provided for a '{order_type}' order.")
            
        try:
            price = float(price)
        except (ValueError, TypeError):
            raise ValueError("Price must be a valid number.")
            
        if price <= 0:
            raise ValueError(f"Invalid price: {price}. Must be strictly greater than 0.")
            
        return price
        
    # For MARKET orders, the price is not mandatory and can be None.
    # However, if explicitly specified, we can optionally parse it.
    if price is not None:
        try:
            price = float(price)
            if price <= 0:
                raise ValueError(f"Invalid price: {price}. Should be greater than 0 if provided.")
            return price
        except (ValueError, TypeError):
            raise ValueError("Provided price for MARKET order must be a valid number.")
            
    return None
