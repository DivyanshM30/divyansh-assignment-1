import time
import math
import logging
from typing import Any, Dict
from binance import Client, exceptions as binance_exceptions
# By Divyansh Mishra
logger = logging.getLogger("binance_bot")

class BasicBot:
    """A simplified Binance Futures (USDT-M) bot using python-binance."""

    def __init__(self, api_key: str, api_secret: str, testnet: bool = True, recv_window: int = 5000):
        # python-binance supports testnet=True which switches to test endpoints
        self.client = Client(api_key, api_secret, testnet=testnet)
        self.recv_window = recv_window

    def exchange_info(self) -> Dict[str, Any]:
        return self.client.futures_exchange_info()

    def validate_symbol(self, symbol: str) -> bool:
        info = self.exchange_info()
        for s in info.get("symbols", []):
            if s["symbol"] == symbol:
                return True
        return False

    def get_symbol_filters(self, symbol: str) -> Dict[str, Any]:
        info = self.exchange_info()
        for s in info.get("symbols", []):
            if s["symbol"] == symbol:
                return {f['filterType']: f for f in s.get('filters', [])}
        return {}

    def _round_to_step(self, value: float, step: float) -> float:
        # Round `value` to nearest allowed step (lot size precision)
        if step == 0:
            return value
        precision = max(0, int(round(-math.log10(step))))
        return float(round(value, precision))

    def place_market_order(self, symbol: str, side: str, quantity: float, reduce_only: bool = False) -> Dict[str, Any]:
        try:
            logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")
            resp = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity,
                reduceOnly=reduce_only,
                recvWindow=self.recv_window
            )
            logger.info(f"Order response: {resp}")
            return resp
        except binance_exceptions.BinanceAPIException as e:
            logger.exception("BinanceAPIException during market order")
            raise
        except Exception:
            logger.exception("Unexpected error during market order")
            raise

    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float, timeInForce: str = "GTC", reduce_only: bool = False) -> Dict[str, Any]:
        try:
            logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")
            resp = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                timeInForce=timeInForce,
                quantity=quantity,
                price=str(price),
                reduceOnly=reduce_only,
                recvWindow=self.recv_window
            )
            logger.info(f"Order response: {resp}")
            return resp
        except binance_exceptions.BinanceAPIException:
            logger.exception("BinanceAPIException during limit order")
            raise
        except Exception:
            logger.exception("Unexpected error during limit order")
            raise

    def place_twap(self, symbol: str, side: str, total_qty: float, slices: int, interval_seconds: int = 10) -> Dict[str, Any]:
        results = []
        per_qty = total_qty / slices
        logger.info(f"Starting TWAP: {symbol} {side} total={total_qty} slices={slices} per_slice={per_qty}")
        for i in range(slices):
            try:
                resp = self.place_market_order(symbol, side, per_qty)
                results.append(resp)
            except Exception as e:
                logger.exception("TWAP slice failed")
                results.append({"error": str(e)})
            if i < slices - 1:
                time.sleep(interval_seconds)
        return {"twap_results": results}

    def place_stop_limit(self, symbol: str, side: str, quantity: float, stop_price: float, limit_price: float, timeInForce: str = "GTC") -> Dict[str, Any]:
        try:
            logger.info(f"Placing STOP-LIMIT: {symbol} {side} qty={quantity} stopPrice={stop_price} price={limit_price}")
            resp = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='STOP',
                timeInForce=timeInForce,
                quantity=quantity,
                stopPrice=str(stop_price),
                price=str(limit_price),
                recvWindow=self.recv_window
            )
            logger.info(f"Order response: {resp}")
            return resp
        except binance_exceptions.BinanceAPIException:
            logger.exception("BinanceAPIException during stop-limit order")
            raise
        except Exception:
            logger.exception("Unexpected error during stop-limit order")
            raise
