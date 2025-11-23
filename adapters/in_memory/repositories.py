from typing import Dict, Optional

from core.accounts.application.ports import AccountRepository
from core.accounts.domain.models import Account, Money


class InMemoryAccountRepository(AccountRepository):
    """
    메모리에 dict로만 저장하는 간단한 구현체.
    - 테스트 / 데모용으로 사용.
    """

    def __init__(self) -> None:
        self._storage: Dict[int, Account] = {}

    def get_by_id(self, account_id: int) -> Optional[Account]:
        return self._storage.get(account_id)

    def save(self, account: Account) -> None:
        self._storage[account.id] = account

    def create_account(self, account_id: int, initial_balance: int = 0) -> Account:
        """데모용: 초기 잔액으로 계좌를 하나 만들어 저장."""
        account = Account(id=account_id, balance=Money(initial_balance))
        self.save(account)
        return account
