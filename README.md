# Binance Futures Testnet Trading Bot

A simple Python CLI bot to place BUY/SELL MARKET and LIMIT orders on Binance USDT-M Futures Testnet.

## Features
- Place MARKET and LIMIT orders (BUY/SELL)
- CLI input validation
- Structured code (API/client, order logic, CLI)
- Logging of all API requests, responses, and errors
- Exception handling

## Setup
1. **Clone repo or unzip folder**
2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```
3. **Register on Binance Futures Testnet** and generate API credentials:
   - https://testnet.binancefuture.com
4. **Set environment variables:**
   - `BINANCE_API_KEY` and `BINANCE_API_SECRET`
   - On Windows PowerShell:
     ```powershell
     $env:BINANCE_API_KEY="your_key"
     $env:BINANCE_API_SECRET="your_secret"
     ```

## Usage
From the `trading_bot` directory:
```sh
python cli.py place-order --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.001
python cli.py place-order --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.001 --price 50000
```

## Log Files
- All API requests, responses, and errors are logged to `trading_bot.log`.

## Assumptions
- User has valid Binance Futures Testnet API credentials
- Python 3.x is installed

## Requirements
See `requirements.txt`.
