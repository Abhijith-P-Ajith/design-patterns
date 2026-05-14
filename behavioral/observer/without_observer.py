# Without Observer — notifier must know every dependent explicitly

class StockMarket:
    def __init__(self):
        self.price = 100
        # Must import and hold references to ALL subscribers
        from email_alert import EmailAlert
        from sms_alert import SMSAlert
        from dashboard import Dashboard
        self.email = EmailAlert()
        self.sms = SMSAlert()
        self.dashboard = Dashboard()

    def set_price(self, price):
        self.price = price
        # Hardcoded — adding a new subscriber = edit this class
        self.email.notify(price)
        self.sms.notify(price)
        self.dashboard.update(price)

# StockMarket is now tightly coupled to every consumer