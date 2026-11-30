class Payment:
    def pay(self):
        print("Pay processing...")


class UPIPayment(Payment):
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        print("UPI payment of ${} successful".format(self.amount))


class CardPayment(Payment):
    def __init__(self, amount):
        self.amount = amount

    def pay(self):
        print("Card payment of ${} successful.".format(self.amount))


payments = [UPIPayment(500), CardPayment(1000)]

for payment in payments:
    payment.pay()
