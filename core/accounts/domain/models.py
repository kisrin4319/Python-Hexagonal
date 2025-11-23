from dataclasses import dataclass


@dataclass
class Money:
    amount: int

    def minus(self, other: "Money") -> "Money":
        """현재 금액에서 other를 뺀다. 부족하면 예외."""
        if other.amount > self.amount:
            raise ValueError("잔액이 부족합니다.")
        return Money(self.amount - other.amount)

    def plus(self, other: "Money") -> "Money":
        """현재 금액에 other를 더한다."""
        return Money(self.amount + other.amount)


@dataclass
class Account:
    id: int
    balance: Money

    def withdraw(self, amount: Money) -> None:
        """출금 비즈니스 규칙."""
        if amount.amount <= 0:
            raise ValueError("출금 금액은 0보다 커야 합니다.")
        self.balance = self.balance.minus(amount)

    def deposit(self, amount: Money) -> None:
        """입금 비즈니스 규칙."""
        if amount.amount <= 0:
            raise ValueError("입금 금액은 0보다 커야 합니다.")
        self.balance = self.balance.plus(amount)
