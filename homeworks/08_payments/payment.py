from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def get_amount(self):
        pass

    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def process(self, amount = None):
        pass

class BasicPayment(Payment):
    def __init__(self, amount):
        self.amount = amount

    def get_amount(self):
        return self.amount

    def get_description(self):
        return "Basic Payment"

    def process(self, amount=None):
        if amount is None:
            amount = self.get_amount()
        print(f"Processing payment: {amount:.2f} UAH")

        self.amount = self.get_amount()
        self.description = self.get_description()