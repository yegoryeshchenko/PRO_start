import math
from enum import Enum


class Status(Enum):
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    PENDING = "pending"


class Sale:
    total_attempts = 0
    created_count = 0

    def __init__(self, id=None, product=None, category=None,
                 quantity=None, price=None, status=None) -> None:
        Sale.total_attempts += 1

        fields = (id, product, category, quantity, price, status)
        if any(f is None or str(f).strip() == "" for f in fields):
            raise ValueError('all fields are required')

        try:
            id = int(str(id).strip())
            quantity = int(str(quantity).strip())
            price = round(float(price), 2)
        except ValueError:
            raise ValueError('id and quantity must be integers, price must be a number')

        if not math.isfinite(price) or price <= 0:
            raise ValueError('price must be positive')
        if quantity <= 0:
            raise ValueError('quantity must be positive')
        if not str(product).strip() or not str(category).strip():
            raise ValueError('product and category cannot be empty')
        try:
            status = Status(str(status).strip().lower())
        except ValueError:
            raise ValueError(f'Invalid status: {status!r}')

        self.id = id
        self.product = product
        self.category = category
        self.quantity = quantity
        self.price = price
        self.status = status

        Sale.created_count += 1
