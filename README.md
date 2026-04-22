# Binance Futures Testnet Trading Bot

A simple CLI tool to place orders on the Binance USDT-M Futures Testnet.

---

## Setup

**1. Clone the repo and install dependencies**

```bash
pip install -r requirements.txt
```

**2. Get testnet API credentials**

- Register at https://testnet.binancefuture.com
- Go to API Management and generate a key pair

**3. Set your credentials as environment variables**

```bash
export BINANCE_API_KEY=your_api_key_here
export BINANCE_API_SECRET=your_api_secret_here
```

On Windows:
```cmd
set BINANCE_API_KEY=your_api_key_here
set BINANCE_API_SECRET=your_api_secret_here
```

---

## Usage

```
python cli.py --symbol SYMBOL --side BUY|SELL --type MARKET|LIMIT|STOP_MARKET --qty QTY [--price PRICE] [--stop-price STOP_PRICE]
```

### Examples

**Market buy:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01
```

**Limit sell:**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01 --price 85000
```

**Stop market:**
```bash
python cli.py --symbol ETHUSDT --side SELL --type STOP_MARKET --qty 0.1 --stop-price 2900
```

**Sample output:**
```
--- Order Request ---
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
---------------------

--- Order Response ---
  Order ID     : 4812903
  Status       : FILLED
  Executed Qty : 0.01
  Avg Price    : 83412.50
  Client ID    : web_xK9mTz1abc
----------------------

Order placed successfully.
```

---

## Logs

Logs are written to `logs/bot_YYYYMMDD.log`. Each run appends to the current day's file.

The log file captures:
- The full request params (excluding signature)
- Raw API response
- Order status and IDs
- Any errors or validation failures

Sample log files from a market order and a limit order are included in the `logs/` directory.

---

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py         # Signs requests and handles HTTP
    orders.py         # Order placement logic
    validators.py     # Input sanitization and validation
    logging_config.py # File + console logger setup
  cli.py              # Argparse CLI entry point
  logs/               # Log output
  requirements.txt
  README.md
```

---

## Assumptions

- Only USDT-M perpetual futures are targeted (base URL: `https://testnet.binancefuture.com`)
- `timeInForce` is hardcoded to `GTC` for LIMIT orders — suitable for testnet purposes
- Credentials are passed via environment variables, not CLI flags, to avoid accidental exposure in shell history
- No position management or account queries are in scope — just order placement
