# With Observer — loose coupling via subscription

class StockMarket:
    def __init__(self):
        self.price = 0
        self._subscribers = []

    def subscribe(self, observer):
        self._subscribers.append(observer)

    def unsubscribe(self, observer):
        self._subscribers.remove(observer)

    def set_price(self, price):
        self.price = price
        for sub in self._subscribers:  # Knows nothing about WHO
            sub.update(price)

class EmailAlert:
    def update(self, price):
        print(f"Email: stock is now {price}")

class SMSAlert:
    def update(self, price):
        print(f"SMS: stock is now {price}")

market = StockMarket()
market.subscribe(EmailAlert())
market.subscribe(SMSAlert())

market.set_price(150)
# Adding new subscriber = just call subscribe(), touch nothing else
