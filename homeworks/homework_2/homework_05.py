class BankAccount:

    def __init__(self, owner: str, account_number: int, balance: int = 0):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance

    def get_balance(self) -> int:
        return self._balance

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Сума поповнення має бути більшою за нуль")
        self._balance += amount

    def withdraw(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Сума зняття має бути більшою за нуль")
        if amount > self._balance:
            raise ValueError(
                f"Недостатньо коштів: баланс {self._balance}, запитано {amount}"
            )
        self._balance -= amount

    def transfer(self, other_account: "BankAccount", amount: int) -> None:
        if other_account.account_number == self.account_number:
            raise ValueError("Переказ відхилено: не можна переказати кошти на той самий рахунок")
        if amount <= 0:
            raise ValueError("Переказ відхилено: сума має бути більшою за нуль")
        if amount > self._balance:
            raise ValueError(
                f"Переказ відхилено: недостатньо коштів "
                f"(баланс {self._balance}, запитано {amount})"
            )
        self.withdraw(amount)
        other_account.deposit(amount)

    def __str__(self) -> str:
        return (f"Рахунок №{self.account_number} "
                f"(власник: {self.owner}, баланс: {self._balance})")

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self.account_number == other.account_number

    def __lt__(self, other: "BankAccount") -> bool:
        if not isinstance(other, BankAccount):
            return NotImplemented
        return self._balance < other._balance

    def __hash__(self) -> int:
        return hash(self.account_number)


if __name__ == "__main__":
    acc1 = BankAccount("Іван", 1001, 500)
    acc2 = BankAccount("Марія", 1002)

    print("Початковий стан:")
    print(acc1)
    print(acc2)

    acc1.deposit(200)
    print(f"\nПісля поповнення acc1 на 200: {acc1.get_balance()}")

    acc1.withdraw(100)
    print(f"Після зняття 100 з acc1: {acc1.get_balance()}")

    acc1.transfer(acc2, 300)
    print("\nПісля переказу 300 з acc1 на acc2:")
    print(acc1)
    print(acc2)

    print(f"\nacc1 == acc2: {acc1 == acc2}")
    print(f"acc1 < acc2: {acc1 < acc2}")
    print(f"acc2 < acc1: {acc2 < acc1}")
    print("Відсортовано за балансом:", [a.owner for a in sorted([acc1, acc2])])
