# Binance Futures Testnet Trading CLI Bot

A robust, highly-structured Command Line Interface (CLI) application developed in Python to place orders securely on the Binance Futures Testnet (USDT-M). This bot simplifies interacting with the Binance API by providing clear input validation, extensive error handling, and file-based logging.

## Features

- **Order Types**: Supports `MARKET`, `LIMIT`, and `STOP_MARKET` order types on the Futures Testnet.
- **Enhanced CLI UX**: Powered by [Typer](https://typer.tiangolo.com/), interacting with this bot is simple and requires minimal syntax.
- **Robust Error Handling**: Automatically wraps all API errors to avoid unexpected traceback crashes.
- **Detailed Logging**: Powered by [Loguru](https://github.com/Delgan/loguru) using dual handlers (Clean console + rotated file sink).

## Prerequisites

- **Python 3.9+**
- A **Binance Testnet Account** (with an initialized Futures account to ensure accurate test funds). API keys can be requested on the [Binance Futures Testnet platform](https://testnet.binancefuture.com).

## Setup Steps

Follow exactly these commands to clone, set up your variables, and structure your virtual environment:

1. **Clone the Repository**
   ```bash
   git clone <repository_url_here>
   cd trading_bot
   ```

2. **Create and Activate a Virtual Environment**
   ```bash
   # Create a virtual environment
   python -m venv .venv
   
   # Activate it (Windows)
   .venv\Scripts\activate
   
   # Activate it (macOS/Linux)
   source .venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. Create or copy a `.env` file within the root directory (where `requirements.txt` lives). There might be a `.env.example` file included in this directory to serve as a template.
2. Open `.env` and configure your API Keys:
   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_api_secret_here
   ```

> **CRITICAL**: The `.env` file contains highly sensitive private keys! Never commit this file to public version control or share it. Our `.gitignore` strictly protects it.

## Usage Examples

With your `.venv` activated and `.env` properly loaded, here's how to run the CLI bot:

> **Note**: `volume` on Binance USDT-M Futures refers to the absolute quantity of the base asset to trade (e.g., fractional BTC).

**1. A MARKET BUY Order**
```bash
python cli.py trade BTCUSDT BUY MARKET 0.001
```

**2. A LIMIT SELL Order**
```bash
python cli.py trade BTCUSDT SELL LIMIT 0.001 --price 95000.5
```

**3. A STOP_MARKET Order**
*(This order will execute a market order once the stop price condition is triggered)*
```bash
python cli.py trade BTCUSDT SELL STOP_MARKET 0.001 --stop-price 88000.0
```

To see an automatic help breakdown of all commands flag details:
```bash
python cli.py trade --help
```

## Project Structure

```plaintext
trading_bot/
├── .env                  # Environment Variables Setup (Ignored by Git)
├── .gitignore            # Rules indicating ignored caches, VENVs, and secrets
├── requirements.txt      # Required dependencies specifications
├── cli.py                # Core Typer Entrypoint. Accepts flags and connects inputs.
└── bot/
    ├── __init__.py       
    ├── client.py         # Handles auth loading and Binance client initialization 
    ├── logging_config.py # Loguru initialization settings for output formats 
    ├── orders.py         # Mapped logic processing inputs via the API
    └── validators.py     # Static input validation functionality protecting our API call bounds
```

## Assumptions & Design Decisions

- **Enhanced CLI UX (Bonus)**: We introduced `Typer` due to its elegant usage of type hints instead of `argparse`. It cleanly parses user input while remaining concise.
- **Dual Logging Model**: Using `loguru`, the bot streams easily-readable output (`INFO` Level) entirely independent of the log file sink. The log file (`trading_bot.log`) dynamically collects full granular `DEBUG` tracebacks in rotation (configured at 1 MB) to prevent permanent memory growth over time.
- **Third Order Type (Bonus)**: To fulfill the bonus constraint, logic surrounding `STOP_MARKET` types alongside `stop_price` properties was seamlessly integrated into `validators.py` and `orders.py`.
