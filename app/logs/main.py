import logging
import os
from app.client import BinanceFuturesClient
from app.cli import parse_args
from app.exceptions import BinanceAPIException, InputValidationException

# Setup logging
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)


def main():
    try:
        args = parse_args()

        print("\n--- ORDER REQUEST SUMMARY ---")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        if args.type == "LIMIT":
            print(f"Price: {args.price}")
        print("-----------------------------\n")

        client = BinanceFuturesClient()

        response = client.place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
        )

        print("✅ ORDER SUCCESS")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))
        print("Avg Price:", response.get("avgPrice"))

    except InputValidationException as e:
        print("❌ Input Error:", e)
        logger.error(f"Input validation failed: {e}")

    except BinanceAPIException as e:
        print("❌ Binance API Error:", e)
        logger.error(f"API error: {e}")

    except Exception as e:
        print("❌ Unexpected Error:", e)
        logger.exception("Unexpected failure")


if __name__ == "__main__":
    main()
