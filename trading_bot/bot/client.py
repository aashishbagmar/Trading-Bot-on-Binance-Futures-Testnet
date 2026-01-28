import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        self.logger = logging.getLogger(__name__)
        self.client = Client(api_key, api_secret)
        if testnet:
            self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
            self.client.FUTURES_WEBSOCKET_URL = 'wss://stream.binancefuture.com/ws'
        self.logger.info('Binance Futures Client initialized (testnet=%s)', testnet)

    def place_order(self, **kwargs):
        try:
            self.logger.info('Placing order: %s', kwargs)
            response = self.client.futures_create_order(**kwargs)
            self.logger.info('Order response: %s', response)
            return response
        except (BinanceAPIException, BinanceRequestException) as e:
            self.logger.error('API error: %s', e)
            raise
        except Exception as e:
            self.logger.error('Unexpected error: %s', e)
            raise
