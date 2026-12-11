import os
from BankAccount import BankAccount
class Bank:
    def __init__(self):
        # Храним список всех счетов (и BankAccount, и SavingsAccount)
        self.accounts: list[BankAccount] = []

    def find_account(self, account_id: int) -> BankAccount | None:
        # По ТЗ: перебираем счета циклом for и возвращаем объект или None
        for account in self.accounts:
            if account.id == account_id:
                return account
        return None

    def add_account(self, account: BankAccount) -> bool:
        if self.find_account(account.id) is not None:
            return False
        self.accounts.append(account)
        return True

    def transfer(self, from_id: int, to_id: int, amount: int) -> bool:
        if from_id == to_id:
            return False

        from_acc = self.find_account(from_id)
        to_acc = self.find_account(to_id)

        if from_acc is None or to_acc is None:
            return False
        if from_acc.status != "Активен" or to_acc.status != "Активен":
            return False

        if from_acc.currency != to_acc.currency:
            return False

        if not from_acc.withdraw(amount):
            return False

        if not to_acc.deposit(amount):
            from_acc.deposit(amount)
            return False

        return True
    