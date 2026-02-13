import time
import hmac
import hashlib
import requests
import logging
from urllib.parse import urlencode
from .config import API_KEY, API_SECRET, BINANCE_BASE_URL
from .exceptions import BinanceAPIException

logger = logging.getLogger(__name__)


class BinanceFuturesClient:
    def __init__(self):
        self.base_url = BINANCE_BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": API_KEY
        })

    def _sign(self, params: dict) -> dict:
        query_string = urlencode(params)
        signature = hmac.new(
            API_SECRET.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def _post(self, endpoint: str, params: dict):
        try:
            params["timestamp"] = int(time.time() * 1000)
            signed_params = self._sign(params)

            url = f"{self.base_url}{endpoint}"

            logger.info(f"REQUEST: POST {url} | params={params}")

            response = self.session.post(url, params=signed_params, timeout=10)
            data = response.json()

            logger.info(f"RESPONSE: {data}")

            if response.status_code != 200:
                raise BinanceAPIException(data)

            return data

        except requests.RequestException as e:
            logger.exception("Network error")
            raise BinanceAPIException(str(e))

    def place_order(self, symbol, side, order_type, quantity, price=None):
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }

        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        return self._post("/fapi/v1/order", params)
