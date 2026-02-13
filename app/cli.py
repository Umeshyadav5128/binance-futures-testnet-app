import argparse
from .exceptions import InputValidationException


def validate_inputs(args):
    if args.side not in ["BUY", "SELL"]:
        raise InputValidationException("Side must be BUY or SELL")

    if args.type not in ["MARKET", "LIMIT"]:
        raise InputValidationException("Order type must be MARKET or LIMIT")

    if args.quantity <= 0:
        raise InputValidationException("Quantity must be positive")

    if args.type == "LIMIT" and args.price is None:
        raise InputValidationException("Price is required for LIMIT orders")


def parse_args():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Order App")

    parser.add_argument("--symbol", required=True, help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()
    validate_inputs(args)

    return args
