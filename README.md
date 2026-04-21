# Binance Futures Trading Bot

## Setup
pip install -r requirements.txt

## Configure
Add API keys in .env

## Run

Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000

## Features
- Market & Limit orders
- BUY / SELL support
- CLI input validation
- Logging (bot.log)
- Error handling

## Assumptions
- Using Binance Futures Testnet
- Only USDT-M pairs supported