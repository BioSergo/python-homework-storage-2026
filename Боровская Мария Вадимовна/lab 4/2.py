#!/usr/bin/env python3

START_BALANCE = 0
MIN_TRANSACTION = 1
MAX_WITHDRAW_PERCENT = 0.5


class BankAccount:
    """Банковский счет"""

    def __init__(self, owner, balance=START_BALANCE):
        """
        Инициализация счета

        :param owner: имя владельца счета
        :param balance: начальный баланс
        """
        self._owner = owner
        self._balance = balance
        self._history = []

    @property
    def owner(self):
        """
        Возвращает имя владельца

        :return: имя владельца счета
        """
        return self._owner

    @property
    def balance(self):
        """
        Возвращает текущий баланс

        :return: текущий баланс
        """
        return self._balance

    def get_history(self):
        """
        Возвращает копию истории транзакций

        :return: список строк с историей операций
        """
        return self._history.copy()

    def deposit(self, amount):
        """
        Пополнение счета

        :param amount: сумма пополнения
        :raises ValueError: если сумма меньше MIN_TRANSACTION
        """
        if amount < MIN_TRANSACTION:
            raise ValueError("сумма пополнения слишком мала")
        self._balance += amount
        self._history.append(f"пополнение: +{amount}")

    def withdraw(self, amount):
        """
        Снятие со счета

        :param amount: сумма снятия
        :raises ValueError: если сумма меньше MIN_TRANSACTION или больше баланса
        """
        if amount < MIN_TRANSACTION:
            raise ValueError("сумма снятия слишком мала")
        if amount > self._balance:
            raise ValueError("недостаточно средств")
        self._balance -= amount
        self._history.append(f"снятие: -{amount}")

    @classmethod
    def create_account(cls, owner):
        """
        Публичный метод для создания счета

        :param owner: имя владельца
        :return: новый экземпляр счета
        """
        return cls(owner)


class SavingsAccount(BankAccount):
    """Сберегательный счет"""

    def __init__(self, owner, balance, interest_rate):
        """
        Инициализация сберегательного счета

        :param owner: имя владельца
        :param balance: начальный баланс
        :param interest_rate: процентная ставка
        """
        super().__init__(owner, balance)
        self._interest_rate = interest_rate

    @property
    def interest_rate(self):
        """
        Возвращает процентную ставку

        :return: процентная ставка
        """
        return self._interest_rate

    @interest_rate.setter
    def interest_rate(self, value):
        """
        Устанавливает процентную ставку

        :param value: новая процентная ставка
        """
        self._interest_rate = value

    def add_interest(self):
        """
        Начисляет проценты на баланс

        :return: None
        """
        self.deposit(self.balance * self.interest_rate)

    def withdraw(self, amount):
        """
        Снятие с ограничением 50% от баланса

        :param amount: сумма снятия
        :raises ValueError: если сумма больше 50% баланса
        """
        max_allowed = self.balance * MAX_WITHDRAW_PERCENT
        if amount > max_allowed:
            raise ValueError("нельзя снять больше 50% баланса")
        super().withdraw(amount)


if __name__ == "__main__":
    schet = BankAccount.create_account("Иван")
    schet.deposit(1000)
    schet.withdraw(300)

    print(f"баланс после операций: {schet.balance}")

    print("ошибки")
    try:
        schet.deposit(-50)
    except ValueError as oshibka:
        print(f"ошибка пополнения: {oshibka}")

    try:
        schet.withdraw(5000)
    except ValueError as oshibka:
        print(f"ошибка снятия: {oshibka}")

    print("прямое изменение баланса")
    try:
        schet.balance = 999999
    except AttributeError as oshibka:
        print(f"ошибка изменения: {oshibka}")

    print("история операций")
    print(schet.get_history())

    print("полиморфизм")
    sber = SavingsAccount("Мария", 2000, 0.1)
    for tek_schet in (schet, sber):
        try:
            tek_schet.withdraw(1100)
            print(f"у {tek_schet.owner} успешно снято")
        except ValueError as oshibka:
            print(f"у {tek_schet.owner} ошибка: {oshibka}")
