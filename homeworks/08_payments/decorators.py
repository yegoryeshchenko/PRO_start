from payment import Payment

class PaymentDecorator(Payment):
    def __init__(self, payment:Payment):
        self.payment = payment

    def get_amount(self):
        return self.payment.get_amount()

    def get_description(self):
        return self.payment.get_description()

    def process(self, amount=None):
        if amount is None:
            amount = self.get_amount()
        return self.payment.process(amount=amount)


class CommissionDecorator(PaymentDecorator):
    def get_amount(self):
        amount = super().get_amount()
        return amount * 1.02

    def get_description(self):
        description = super().get_description()
        return description + " + Commission 2%"


class TaxDecorator(PaymentDecorator):
    def get_amount(self):
        amount = super().get_amount()
        return amount + amount * 0.05

    def get_description(self):
        description = super().get_description()
        return description + " + Tax 5%"


class InsuranceDecorator(PaymentDecorator):
    def get_amount(self):
        amount = super().get_amount()
        return amount + 20

    def get_description(self):
        description = super().get_description()
        return description + " + Insurance costs 20UAH"


class LoggingDecorator(PaymentDecorator):
    def process(self, amount = None):
        if amount is None:
            amount = self.get_amount()
        print(f"Processing payment: {amount:.2f} UAH")
        super().process(amount = amount)
        print(f"Processing payment finished: {amount:.2f} UAH")

class NotificationDecorator(PaymentDecorator):
    def process(self, amount = None):
        if amount is None:
            amount = self.get_amount()
        super().process(amount=amount)
        print(f"Notification: Payment successfully processed")

