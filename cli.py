import argparse
from bot.client import get_client
from bot.validators import validate_side, validate_order_type, validate_price
from bot.logging_config import setup_logger
from bot.orders import place_order, mock_order

def main():
    setup_logger()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    parser.add_argument("--mock", action="store_true", help="Run in mock mode")
    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_price(args.type, args.price)

        client = get_client()

        print("\n=== ORDER SUMMARY ===")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        print(f"Price: {args.price}")

        if args.mock:
            order = mock_order(
                args.symbol,
                args.side,
                args.type,
                args.quantity,
                args.price,
                args.stop_price
            )
        else:
            order = place_order(
                client,
                args.symbol,
                args.side,
                args.type,
                args.quantity,
                args.price,
                args.stop_price
            )
        print("\n=== ORDER RESPONSE ===")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")
        print(f"Avg Price: {order.get('avgPrice')}")

        print("\n✅ Order placed successfully!")

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    main()