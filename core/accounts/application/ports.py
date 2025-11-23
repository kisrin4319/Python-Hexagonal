from abc import ABC, abstractmethod
from typing import Optional

from core.accounts.domain.models import Account


class AccountRepository(ABC):
    """계좌 영속성에 대한 Port (인터페이스)."""

    @abstractmethod
    def get_by_id(self, account_id: int) -> Optional[Account]:
        """ID로 계좌 조회."""
        ...

    @abstractmethod
    def save(self, account: Account) -> None:
        """계좌 저장."""
        ...
