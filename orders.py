from .client import BinanceClient
from .logging_config import setup_logger

logger = setup_logger()

ORDER_ENDPOINT = "/fapi/v1/order"


def place_order(
    client: BinanceClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None,
    stop_price: float = None,
) -> dict:
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        params["price"] = price
        params["timeInForce"] = "GTC"

    if order_type == "STOP_MARKET":
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_MARKET orders.")
        params["stopPrice"] = stop_price

    logger.info(
        "Placing %s %s order | symbol=%s qty=%s price=%s",
        side,
        order_type,
        symbol,
        quantity,
        price or stop_price or "N/A",
    )

    response = client.post(ORDER_ENDPOINT, params)

    logger.info(
        "Order placed | orderId=%s status=%s executedQty=%s",
        response.get("orderId"),
        response.get("status"),
        response.get("executedQty"),
    )

    return response
