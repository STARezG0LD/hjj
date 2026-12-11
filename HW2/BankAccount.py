import os
class BankAccount():
    Currencies = ("RUB", "USD", "EUR", "KZT", "CNY")
    def __init__(self, id: int, name: str, balance: int, currency: str):
        if currency not in self.Currencies:
            print("Это валюта не поддерживается.")
        if not isinstance(balance, int) or isinstance(balance, bool) or balance < 0:
            print("Начальный баланс должен быть целочисленным и неотрицательным.")
        self.id = id
        self.name = name
        if balance >= 0:
            self._balance = balance
        else:
            raise ValueError("Че ты борщишь")
        self.currency = currency
        self.status = "Активен"
    def deposit(self, amount: float) -> bool: 
        if isinstance(amount, bool) or amount <= 0:
            return False
        if self.status != "Активен":
            return False
        self._balance += amount
        return True
    
    def withdraw(self, amount: float) -> bool:
        if isinstance(amount, bool) or amount <= 0:
            return False
        if self.status != "Активен" or self._balance < amount:
            return False
        self._balance -= amount
        return True
    def freeze(self) -> bool:
        if self.status == "Активен":
            self.status = "Заморожен"
            return True
        return False
    def unfreeze(self) -> bool:
        if self.status == "Заморожен":
            self.status = "Активен"
            return True
        return False
    def close(self) -> bool:
        if self._balance == 0 and self.status != "Закрыт":
            self.status = "Закрыт"
            return True
        return False
    def get_account_info(self):
        print(f"ID: {self.id},\nИмя: {self.name},\nБаланс: {self._balance},\nВалюта: {self.currency},\nСтатус: {self.status}")

chamber = BankAccount(1,"Влад", 303, "RUB")
chamber.deposit(200)
chamber.freeze()
chamber.unfreeze()
chamber.withdraw(503)
chamber.close()
chamber.get_account_info()