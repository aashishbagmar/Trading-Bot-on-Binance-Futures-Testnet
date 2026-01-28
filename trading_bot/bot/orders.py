import logging
from .client import BinanceFuturesClient

class OrderManager:
    def __init__(self, client: BinanceFuturesClient):
        self.client = client
        self.logger = logging.getLogger(__name__)

    def create_order(self, symbol, side, order_type, quantity, price=None):
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity
        }
        if order_type.upper() == 'LIMIT':
            params['price'] = price
            params['timeInForce'] = 'GTC'
        try:
            response = self.client.place_order(**params)
            return {
                'orderId': response.get('orderId'),
                'status': response.get('status'),
                'executedQty': response.get('executedQty'),
                'avgPrice': response.get('avgPrice', None),
                'raw': response
            }
        except Exception as e:
            self.logger.error('Order failed: %s', e)
            raise
