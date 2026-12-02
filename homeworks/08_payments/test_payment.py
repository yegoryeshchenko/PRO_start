import pytest

from payment import BasicPayment
from decorators import (
    CommissionDecorator,
    TaxDecorator,
    InsuranceDecorator,
    LoggingDecorator,
    NotificationDecorator
)


@pytest.mark.parametrize("decorator, expected_amount", [
    (CommissionDecorator, 1020),
    (TaxDecorator, 1050),
    (InsuranceDecorator, 1020),
    (LoggingDecorator, 1000),
    (NotificationDecorator, 1000),
])
def test_payment_amount(decorator, expected_amount):
    payment = BasicPayment(1000)
    payment = decorator(payment)

    assert payment.get_amount() == pytest.approx(expected_amount)