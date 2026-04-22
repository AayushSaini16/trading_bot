VALID_SIDES = ("BUY", "SELL")
VALID_ORDER_TYPES = ("MARKET", "LIMIT", "STOP_MARKET")


def validate_symbol(symbol: str) -> str:
    s = symbol.strip().upper()
    if not s:
        raise ValueError("Symbol cannot be empty.")
    return s


def validate_side(side: str) -> str:
    s = side.strip().upper()
    if s not in VALID_SIDES:
        raise ValueError(f"Side must be one of {VALID_SIDES}.")
    return s


def validate_order_type(order_type: str) -> str:
    t = order_type.strip().upper()
    if t not in VALID_ORDER_TYPES:
        raise ValueError(f"Order type must be one of {VALID_ORDER_TYPES}.")
    return t


def validate_quantity(qty: str) -> float:
    try:
        value = float(qty)
    except (ValueError, TypeError):
        raise ValueError("Quantity must be a valid number.")
    if value <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return value


def validate_price(price: str) -> float:
    try:
        value = float(price)
    except (ValueError, TypeError):
        raise ValueError("Price must be a valid number.")
    if value <= 0:
        raise ValueError("Price must be greater than 0.")
    return value
