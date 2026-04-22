#!/usr/bin/env python3
"""
Binance Futures Testnet Trading Bot
Usage: python cli.py --help
"""

import argparse
import os
import sys

from bot.client import BinanceClient
from bot.logging_config import setup_logger
from bot.orders import place_order
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)

logger = setup_logger()


def get_credentials():
    api_key = os.environ.get("BINANCE_API_KEY", "").strip()
    api_secret = os.environ.get("BINANCE_API_SECRET", "").strip()

    if not api_key or not api_secret:
        print("Error: BINANCE_API_KEY and BINANCE_API_SECRET environment variables must be set.")
        sys.exit(1)

    return api_key, api_secret


def print_order_summary(symbol, side, order_type, quantity, price=None, stop_price=None):
    print("\n--- Order Request ---")
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    if stop_price:
        print(f"  Stop Price : {stop_price}")
    print("---------------------")


def print_order_response(resp: dict):
    print("\n--- Order Response ---")
    print(f"  Order ID     : {resp.get('orderId', 'N/A')}")
    print(f"  Status       : {resp.get('status', 'N/A')}")
    print(f"  Executed Qty : {resp.get('executedQty', '0')}")
    avg_price = resp.get('avgPrice') or resp.get('price', 'N/A')
    print(f"  Avg Price    : {avg_price}")
    print(f"  Client ID    : {resp.get('clientOrderId', 'N/A')}")
    print("----------------------")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Place orders on Binance Futures Testnet",
        formatter_class=argparse.RawTextHelpFormatter,
    )

    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="BUY or SELL")
    parser.add_argument(
        "--type",
        dest="order_type",
        required=True,
        choices=["MARKET", "LIMIT", "STOP_MARKET"],
        help="Order type",
    )
    parser.add_argument("--qty", required=True, help="Order quantity")
    parser.add_argument("--price", default=None, help="Limit price (required for LIMIT orders)")
    parser.add_argument("--stop-price", default=None, help="Stop price (required for STOP_MARKET orders)")

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    # validate inputs
    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.qty)

        price = None
        stop_price = None

        if order_type == "LIMIT":
            if not args.price:
                parser.error("--price is required for LIMIT orders.")
            price = validate_price(args.price)

        if order_type == "STOP_MARKET":
            if not args.stop_price:
                parser.error("--stop-price is required for STOP_MARKET orders.")
            stop_price = validate_price(args.stop_price)

    except ValueError as e:
        print(f"Validation error: {e}")
        logger.warning("Input validation failed: %s", e)
        sys.exit(1)

    print_order_summary(symbol, side, order_type, quantity, price, stop_price)

    api_key, api_secret = get_credentials()
    client = BinanceClient(api_key, api_secret)

    try:
        resp = place_order(
            client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price,
        )
        print_order_response(resp)
        print("\nOrder placed successfully.")
        logger.info("CLI session complete — order %s placed.", resp.get("orderId"))

    except (ConnectionError, TimeoutError) as e:
        print(f"\nNetwork error: {e}")
        logger.error("Network failure: %s", e)
        sys.exit(1)

    except RuntimeError as e:
        print(f"\nAPI error: {e}")
        logger.error("Order failed: %s", e)
        sys.exit(1)

    except Exception as e:
        print(f"\nUnexpected error: {e}")
        logger.exception("Unexpected exception")
        sys.exit(1)


if __name__ == "__main__":
    main()
