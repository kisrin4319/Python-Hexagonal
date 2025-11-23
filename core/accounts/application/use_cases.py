from dataclasses import dataclass

from core.accounts.domain.models import Money
from core.accounts.application.ports import AccountRepository


class AccountNotFound(Exception):
    """계좌를 찾을 수 없을 때 던지는 예외."""
    pass


@dataclass
class WithdrawCommand:
    account_id: int
    amount: int


@dataclass
class DepositCommand:
    account_id: int
    amount: int


@dataclass
class GetBalanceQuery:
    account_id: int


class WithdrawUseCase:
    """출금 유즈케이스."""

    def __init__(self, account_repo: AccountRepository) -> None:
        self._account_repo = account_repo

    def execute(self, cmd: WithdrawCommand) -> None:
        account = self._account_repo.get_by_id(cmd.account_id)
        if account is None:
            raise AccountNotFound(f"Account {cmd.account_id} not found")

        account.withdraw(Money(cmd.amount))
        self._account_repo.save(account)


class DepositUseCase:
    """입금 유즈케이스."""

    def __init__(self, account_repo: AccountRepository) -> None:
        self._account_repo = account_repo

    def execute(self, cmd: DepositCommand) -> None:
        account = self._account_repo.get_by_id(cmd.account_id)
        if account is None:
            raise AccountNotFound(f"Account {cmd.account_id} not found")

        account.deposit(Money(cmd.amount))
        self._account_repo.save(account)


class GetBalanceUseCase:
    """잔액 조회 유즈케이스 (Query)."""

    def __init__(self, account_repo: AccountRepository) -> None:
        self._account_repo = account_repo

    def execute(self, query: GetBalanceQuery) -> int:
        account = self._account_repo.get_by_id(query.account_id)
        if account is None:
            raise AccountNotFound(f"Account {query.account_id} not found")
        return account.balance.amount
