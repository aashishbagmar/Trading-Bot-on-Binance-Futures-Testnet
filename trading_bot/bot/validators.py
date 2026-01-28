def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.isalnum():
        raise ValueError('Invalid symbol format.')
    return symbol.upper()

def validate_side(side: str) -> str:
    if side.upper() not in ['BUY', 'SELL']:
        raise ValueError('Side must be BUY or SELL.')
    return side.upper()

def validate_order_type(order_type: str) -> str:
    if order_type.upper() not in ['MARKET', 'LIMIT']:
        raise ValueError('Order type must be MARKET or LIMIT.')
    return order_type.upper()

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError('Quantity must be positive.')
    return quantity

def validate_price(price: float) -> float:
    if price <= 0:
        raise ValueError('Price must be positive.')
    return price
