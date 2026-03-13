import typer
from loguru import logger
from bot.logging_config import setup_logger
from bot.orders import place_futures_order

app = typer.Typer(help="CLI Application for the Binance Futures Testnet (USDT-M).")

@app.callback()
def main():
    """Setup logging when the CLI command starts."""
    setup_logger()

@app.command()
def trade(
    symbol: str = typer.Argument(..., help="Trading symbol, e.g. BTCUSDT"),
    side: str = typer.Argument(..., help="Order side: BUY or SELL"),
    order_type: str = typer.Argument(..., help="Order type: MARKET, LIMIT, or STOP_MARKET"),
    quantity: float = typer.Argument(..., help="Amount of the asset to trade"),
    price: float = typer.Option(None, "--price", "-p", help="Price per unit (required for LIMIT orders)"),
    stop_price: float = typer.Option(None, "--stop-price", "-s", help="Trigger price (required for STOP_MARKET orders)")
):
    """
    Place a trade on the Binance Futures Testnet.
    """
    try:
        # Before execution
        typer.secho(f"\nAttempting to place {order_type} {side} order for {quantity} {symbol}...", fg=typer.colors.CYAN)
        logger.info(f"CLI Trade Command triggered: {order_type} {side} {quantity} {symbol}")

        # Execution
        result = place_futures_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price
        )

        # After execution
        typer.secho("\n✅ Order Placed Successfully!", fg=typer.colors.GREEN, bold=True)
        typer.secho(f"  Order ID:     {result['orderId']}", fg=typer.colors.GREEN)
        typer.secho(f"  Status:       {result['status']}", fg=typer.colors.GREEN)
        typer.secho(f"  Executed Qty: {result['executedQty']}", fg=typer.colors.GREEN)
        typer.secho(f"  Avg Price:    {result['avgPrice']}\n", fg=typer.colors.GREEN)

    except (ValueError, RuntimeError) as e:
        typer.secho(f"\n❌ Order Failed: {e}", fg=typer.colors.RED, bold=True)
        logger.error(f"CLI Order Error: {e}")
        raise typer.Exit(code=1)

if __name__ == "__main__":
    app()
