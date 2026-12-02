class BankAccount:

    def __init__(self, owner: str, account_number: int, balance: float = 0):
        self.owner = owner
        self.account_number = account_number
        self._balance = balance

    def get_balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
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


class SavingsAccount(BankAccount):

    def __init__(self, owner: str, account_number: int,
                 balance: int = 0, interest_rate_percent: float = 0):
        super().__init__(owner, account_number, balance)
        self.interest_rate_percent = interest_rate_percent

    def add_interest(self):
        interest = self._balance * self.interest_rate_percent / 100
        if interest > 0:
            self.deposit(interest)


class BusinessAccount(BankAccount):

    def __init__(self, owner: str, account_number: int,
                 balance: int = 0, credit_limit: int = 0):
        super().__init__(owner, account_number, balance)
        self.credit_limit = credit_limit

    def pay(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Сума платежу має бути більшою за нуль")
        available = self._balance + self.credit_limit
        if amount > available:
            raise ValueError(
                f"Платіж відхилено: доступно {available}, запитано {amount}"
            )
        self._balance -= amount

    def set_credit_limit(self, credit_limit: float):
        if credit_limit < 0:
            raise ValueError("Кредитний ліміт не може бути від'ємним")
        self.credit_limit = credit_limit


if __name__ == "__main__":
    account_ivan = BankAccount("Іван", 1001, 500)
    account_mariia = BankAccount("Марія", 1002, )

    print(account_ivan)
    print(account_mariia)

    account_ivan.deposit(200)
    print(f"Після поповнення acccount_ivan на 200: {account_ivan.get_balance()}")

    account_ivan.withdraw(100)
    print(f"Після зняття 100 з acccount_ivan: {account_ivan.get_balance()}")

    account_ivan.transfer(account_mariia, 300)
    print("\nПісля переказу 300 з acccount_ivan на account_mariia:")
    print(account_ivan)
    print(account_mariia)

    print(f"\nacc1 == acc2: {account_ivan == account_mariia}")
    print(f"account_ivan < account_mariia: {account_ivan < account_mariia}")
    print(f"account_mariia < account_ivan: {account_mariia < account_ivan}")
    print("Відсортовано за балансом:", [a.owner for a in sorted([account_ivan, account_mariia])])

    savings_account = SavingsAccount("Олена", 2001, 1000, interest_rate_percent=5)
    business_account = BusinessAccount("ТОВ Ромашка", 3001, 1000, credit_limit=500)

    print("\n--- Накопичувальний рахунок ---")
    print(savings_account)
    savings_account.add_interest()
    print(f"Після нарахування 5%: {savings_account}")

    print("\n--- Бізнес-рахунок ---")
    print(business_account)
    business_account.pay(1200)
    print(f"Після платежу 1200 (в межах ліміту): {business_account}")
    business_account.set_credit_limit(2000)
    business_account.pay(1500)
    print(f"Після збільшення ліміту до 2000 і платежу 1500: {business_account}")

    print("\n--- Заборонені дії ---")

    try:
        account_ivan.deposit(-50)
    except ValueError as e:
        print(e)

    try:
        account_ivan.withdraw(10000)
    except ValueError as e:
        print(e)

    try:
        account_ivan.transfer(account_ivan, 10)
    except ValueError as e:
        print(e)

    try:
        business_account.pay(99999)
    except ValueError as e:
        print(e)
