CATEGORIES = {"electronics", "clothes", "food", "books"}


class Product:
    def __init__(self, name: str, price: int, quantity: int, category: str):
        self.set_name(name)
        self.set_price(price)
        self.set_quantity(quantity)
        self.set_category(category)

    def get_name(self) -> str:
        return self._name

    def set_name(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Назва не може бути порожньою")
        self._name = value

    def get_price(self) -> int:
        return self._price

    def set_price(self, value: int) -> None:
        if value < 0:
            raise ValueError("Ціна не може бути від'ємною")
        self._price = value

    def get_quantity(self) -> int:
        return self._quantity

    def set_quantity(self, value: int) -> None:
        if value < 0:
            raise ValueError("Кількість не може бути від'ємною")
        self._quantity = value

    def get_category(self) -> str:
        return self._category

    def set_category(self, value: str) -> None:
        if value not in CATEGORIES:
            raise ValueError(f"Невідома категорія: {value}. Доступні: {sorted(CATEGORIES)}")
        self._category = value

    def increase_stock(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Кількість для збільшення має бути більшою за нуль")
        self.set_quantity(self._quantity + amount)

    def decrease_stock(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Кількість для зменшення має бути більшою за нуль")
        if amount > self._quantity:
            raise ValueError("Недостатньо товару на складі")
        self.set_quantity(self._quantity - amount)

    def calculate_total_value(self) -> int:
        return self._price * self._quantity

    def __str__(self) -> str:
        return (f"{self._name} ({self._category}): "
                f"ціна {self._price}, на складі {self._quantity}")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return (self._name, self._category) == (other._name, other._category)

    def __hash__(self) -> int:
        return hash((self._name, self._category))

    def __lt__(self, other: "Product") -> bool:
        if not isinstance(other, Product):
            return NotImplemented
        return self._price < other._price

    def __add__(self, other: "Product") -> "Product":
        if not isinstance(other, Product):
            return NotImplemented
        if self != other:
            raise ValueError("Не можна об'єднати несумісні товари")
        self.set_quantity(self._quantity + other._quantity)
        return self

    def __mul__(self, number: int) -> "Product":
        if not isinstance(number, int):
            return NotImplemented
        self.set_quantity(self._quantity * number)
        return self


if __name__ == "__main__":
    a = Product("Ноутбук", 1000, 5, "electronics")
    b = Product("Ноутбук", 1000, 3, "electronics")
    print(f"Значення а до додавання: a = {a}")
    print(a + b)
    print(f"Значення а до множення: a = {a}")
    print(a * 2)
    a.decrease_stock(2)
    print(a, a.calculate_total_value())
