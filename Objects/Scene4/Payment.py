"""Pure payment logic; no Sprite inheritance needed."""
class Payment:
    VALUES = {"RM 5": 500, "RM 10": 1000, "RM 50": 5000,
              "RM 100": 10000, "5 sen": 5, "10 sen": 10,
              "20 sen": 20, "50 sen": 50}

    def __init__(self, total_price=1500):
        self.totalPrice = total_price  # sen
        self.totalPaid = 0
        self.paymentFinished = False
        self.paymentSuccess = False
        self.paymentFailed = False

    def add_money(self, amount):
        if self.paymentFinished:
            return False
        self.totalPaid += self.VALUES[amount]
        return True

    @property
    def remaining(self):
        return max(0, self.totalPrice-self.totalPaid)

    @property
    def change(self):
        return max(0, self.totalPaid - self.totalPrice)

    def confirm(self):
        """Return True if paid; None if already confirmed."""
        if self.paymentFinished:
            return None
        self.paymentFinished = True
        self.paymentSuccess = self.totalPaid >= self.totalPrice
        self.paymentFailed = not self.paymentSuccess
        return self.paymentSuccess
