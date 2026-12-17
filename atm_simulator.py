from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class BankAccount:
    """Represents a simple bank account with a balance and transaction history."""

    account_holder: str
    balance: float = 1000.0
    min_balance: float = 0.0
    transactions: List[str] = field(default_factory=list)

    def check_balance(self) -> float:
        """Return the current account balance."""
        return round(self.balance, 2)

    def deposit(self, amount: float) -> tuple[bool, str]:
        """Add money to the account if the deposit amount is valid."""
        if amount <= 0:
            return False, "Deposit amount must be greater than zero."

        self.balance += amount
        record = f"DEPOSIT: +${amount:.2f} | Balance: ${self.balance:.2f}"
        self.transactions.append(record)
        return True, f"Successfully deposited ${amount:.2f}. New balance: ${self.balance:.2f}"

    def withdraw(self, amount: float) -> tuple[bool, str]:
        """Withdraw money if the amount is positive and within available balance."""
        if amount <= 0:
            return False, "Withdrawal amount must be greater than zero."

        if amount > self.balance:
            return False, f"Insufficient funds. Available balance is ${self.balance:.2f}."

        if (self.balance - amount) < self.min_balance:
            return False, f"Withdrawal denied. Minimum balance of ${self.min_balance:.2f} must be kept."

        self.balance -= amount
        record = f"WITHDRAW: -${amount:.2f} | Balance: ${self.balance:.2f}"
        self.transactions.append(record)
        return True, f"Please collect your cash: ${amount:.2f}. Remaining balance: ${self.balance:.2f}"
