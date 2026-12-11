import os
from BankAccount import BankAccount

class SavingsAccount(BankAccount):
    def __init__(self, id: int, name: str, balance: int, currency: str, min_balance: int, monthly_rate: float):
        super().__init__(id, name, balance, currency)
        if not isinstance(min_balance, int) or isinstance(min_balance, bool) or min_balance < 0:
            raise ValueError("Минимальный остаток должен быть неотрицательным целым числом.")
        if not isinstance(monthly_rate, int) or isinstance(monthly_rate, bool) or monthly_rate < 0:
            raise ValueError("Месячная ставка должна быть неотрицательным целым числом.")
        if balance < min_balance:
            raise ValueError("Начальный баланс не может быть меньше минимального остатка.")
        self.min_balance = min_balance
        self.monthly_rate = monthly_rate
        
    def withdraw(self, amount: int) -> bool:
        if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
            return False
        if self._balance - amount < self.min_balance:
            return False
        return super().withdraw(amount)
    def apply_monthly_interest(self):
        self._balance += self._balance * self.monthly_rate // 100