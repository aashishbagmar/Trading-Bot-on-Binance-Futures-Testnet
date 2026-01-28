import os
import sys
import typer
from bot.client import BinanceFuturesClient
from bot.orders import OrderManager
from bot.validators import (
    validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
)
from bot.logging_config import setup_logging

app = typer.Typer()

@app.command()
def place_order(
    symbol: str = typer.Option(..., help="Trading symbol, e.g., BTCUSDT"),
    side: str = typer.Option(..., help="Order side: BUY or SELL"),
    order_type: str = typer.Option(..., help="Order type: MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Order price (required for LIMIT)")
):
    setup_logging()
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    if not api_key or not api_secret:
        typer.echo("Error: Please set BINANCE_API_KEY and BINANCE_API_SECRET environment variables.")
        raise typer.Exit(code=1)
    try:
        symbol_v = validate_symbol(symbol)
        side_v = validate_side(side)
        order_type_v = validate_order_type(order_type)
        quantity_v = validate_quantity(quantity)
        price_v = validate_price(price) if order_type_v == 'LIMIT' else None
    except Exception as e:
        typer.echo(f"Input validation error: {e}")
        raise typer.Exit(code=1)
    typer.echo(f"Placing {order_type_v} {side_v} order for {quantity_v} {symbol_v}..." + (f" @ {price_v}" if price_v else ""))
    client = BinanceFuturesClient(api_key, api_secret, testnet=True)
    manager = OrderManager(client)
    try:
        result = manager.create_order(symbol_v, side_v, order_type_v, quantity_v, price_v)
        typer.echo("Order placed successfully!")
        typer.echo(f"Order ID: {result['orderId']}")
        typer.echo(f"Status: {result['status']}")
        typer.echo(f"Executed Qty: {result['executedQty']}")
        typer.echo(f"Avg Price: {result['avgPrice']}")
    except Exception as e:
        typer.echo(f"Order failed: {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()