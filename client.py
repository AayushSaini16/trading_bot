import hashlib
import hmac
import time
from urllib.parse import urlencode

import requests

from .logging_config import setup_logger

BASE_URL = "https://testnet.binancefuture.com"
logger = setup_logger()


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({"X-MBX-APIKEY": self.api_key})

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query = urlencode(params)
        sig = hmac.new(
            self.api_secret.encode("utf-8"),
            query.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = sig
        return params

    def post(self, endpoint: str, params: dict) -> dict:
        signed = self._sign(params)
        url = f"{BASE_URL}{endpoint}"

        logger.debug("POST %s | params: %s", url, {k: v for k, v in signed.items() if k != "signature"})

        try:
            resp = self.session.post(url, params=signed, timeout=10)
        except requests.exceptions.ConnectionError as e:
            logger.error("Network error: %s", e)
            raise ConnectionError(f"Could not reach Binance testnet: {e}") from e
        except requests.exceptions.Timeout:
            logger.error("Request timed out for %s", url)
            raise TimeoutError("Request timed out. Check your connection.")

        logger.debug("Response [%d]: %s", resp.status_code, resp.text)

        if resp.status_code != 200:
            try:
                err = resp.json()
            except Exception:
                err = {"msg": resp.text}
            logger.error("API error %d: %s", resp.status_code, err)
            raise RuntimeError(f"API error {resp.status_code}: {err.get('msg', resp.text)}")

        return resp.json()
