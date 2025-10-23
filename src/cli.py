import argparse
import os
import sys
import logging
from dotenv import load_dotenv
from bot import BasicBot
# By Divyansh Mishra
LOG_FILE = os.path.join(os.path.dirname(__file__), "..", "bot.log")
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger("binance_bot.cli")

def positive_float(x):
    try:
        v = float(x)
    except:
        raise argparse.ArgumentTypeError("Must be a number")
    if v <= 0:
        raise argparse.ArgumentTypeError("Must be > 0")
    return v

def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Simplified Binance Futures Trading Bot CLI")
    subparsers = parser.add_subparsers(dest="cmd", required=True)

    parser.add_argument("--api-key", default=os.getenv("BINANCE_API_KEY"), help="Binance API key (testnet)")
    parser.add_argument("--api-secret", default=os.getenv("BINANCE_API_SECRET"), help="Binance API secret (testnet)")
    parser.add_argument("--testnet", action="store_true", default=True, help="Use binance testnet (default True)")

    p_market = subparsers.add_parser("market", help="Place MARKET order")
    p_market.add_argument("--symbol", required=True)
    p_market.add_argument("--side", choices=["BUY", "SELL"], required=True)
    p_market.add_argument("--quantity", type=positive_float, required=True)

    p_limit = subparsers.add_parser("limit", help="Place LIMIT order")
    p_limit.add_argument("--symbol", required=True)
    p_limit.add_argument("--side", choices=["BUY", "SELL"], required=True)
    p_limit.add_argument("--quantity", type=positive_float, required=True)
    p_limit.add_argument("--price", type=positive_float, required=True)

    p_stop = subparsers.add_parser("stop-limit", help="Place STOP-LIMIT order")
    p_stop.add_argument("--symbol", required=True)
    p_stop.add_argument("--side", choices=["BUY", "SELL"], required=True)
    p_stop.add_argument("--quantity", type=positive_float, required=True)
    p_stop.add_argument("--stop-price", type=positive_float, required=True)
    p_stop.add_argument("--limit-price", type=positive_float, required=True)

    p_twap = subparsers.add_parser("twap", help="Place TWAP (split market order)")
    p_twap.add_argument("--symbol", required=True)
    p_twap.add_argument("--side", choices=["BUY", "SELL"], required=True)
    p_twap.add_argument("--quantity", type=positive_float, required=True)
    p_twap.add_argument("--slices", type=int, default=3)
    p_twap.add_argument("--interval", type=int, default=10, help="Seconds between slices")

    args = parser.parse_args()

    if not args.api_key or not args.api_secret:
        logger.error("API key & secret must be provided via --api-key/--api-secret or .env")
        sys.exit(1)

    bot = BasicBot(args.api_key, args.api_secret, testnet=args.testnet)

    if args.cmd in ("market", "limit", "stop-limit", "twap"):
        if not bot.validate_symbol(args.symbol):
            logger.error(f"Symbol {args.symbol} not found on USDT-M Futures exchange.")
            sys.exit(2)

    try:
        if args.cmd == "market":
            resp = bot.place_market_order(args.symbol, args.side, args.quantity)
            print("Market order response:", resp)

        elif args.cmd == "limit":
            resp = bot.place_limit_order(args.symbol, args.side, args.quantity, args.price)
            print("Limit order response:", resp)

        elif args.cmd == "stop-limit":
            resp = bot.place_stop_limit(args.symbol, args.side, args.quantity, args.stop_price, args.limit_price)
            print("Stop-limit order response:", resp)

        elif args.cmd == "twap":
            resp = bot.place_twap(args.symbol, args.side, args.quantity, args.slices, args.interval)
            print("TWAP summary:", resp)

    except Exception as e:
        logger.exception("Order placement failed")
        print("Error:", str(e))

if __name__ == "__main__":
    main()
