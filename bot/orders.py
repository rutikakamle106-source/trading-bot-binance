import logging
import random
import time

def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        logging.info(f"Placing order: {symbol} {side} {order_type}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        elif order_type == "STOP":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )

        logging.info(f"Response: {order}")
        return order

    except Exception as e:
        logging.error(f"Error placing order: {str(e)}")
        raise

def mock_order(symbol, side, order_type, quantity, price=None, stop_price=None):
    logging.info(f"[MOCK] Placing order: {symbol} {side} {order_type}")

    time.sleep(1)

    mock_response = {
        "orderId": random.randint(100000, 999999),
        "status": "FILLED",
        "executedQty": quantity,
        "avgPrice": price if price else round(random.uniform(50000, 70000), 2)
    }

    logging.info(f"[MOCK RESPONSE]: {mock_response}")
    return mock_response