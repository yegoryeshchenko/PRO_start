from payment import BasicPayment
from decorators import (
    CommissionDecorator,
    TaxDecorator,
    InsuranceDecorator,
    LoggingDecorator,
    NotificationDecorator
)


payment = BasicPayment(1000)
payment = CommissionDecorator(payment)
payment = TaxDecorator(payment)
payment = InsuranceDecorator(payment)
payment = LoggingDecorator(payment)
payment = NotificationDecorator(payment)

print(payment.get_description())
print(f"Total amount: {payment.get_amount():.2f} UAH")

payment.process()

# different order of decorators
payment_2 = BasicPayment(1000)
payment_2 = InsuranceDecorator(payment_2)
payment_2 = CommissionDecorator(payment_2)
payment_2 = TaxDecorator(payment_2)
payment_2 = LoggingDecorator(payment_2)

print(payment_2.get_description())
print(f"Total amount: {payment_2.get_amount():.2f} UAH")
