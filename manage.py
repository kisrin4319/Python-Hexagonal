from core.accounts.application.use_cases import (
    WithdrawUseCase,
    DepositUseCase,
    GetBalanceUseCase,
    WithdrawCommand,
    DepositCommand,
    GetBalanceQuery,
    AccountNotFound,
)
from adapters.in_memory.repositories import InMemoryAccountRepository


def run_demo() -> None:
    # 1. 인메모리 리포지토리 생성
    repo = InMemoryAccountRepository()

    # 2. 계좌 하나 생성 (id=1, 잔액 10,000)
    repo.create_account(account_id=1, initial_balance=10_000)

    # 3. 유즈케이스 인스턴스 준비
    withdraw_uc = WithdrawUseCase(repo)
    deposit_uc = DepositUseCase(repo)
    get_balance_uc = GetBalanceUseCase(repo)

    print("=== 초기 상태 ===")
    print_balance(get_balance_uc, 1)

    # 4. 3,000원 출금
    print("\n=== 3,000원 출금 ===")
    withdraw_uc.execute(WithdrawCommand(account_id=1, amount=3_000))
    print_balance(get_balance_uc, 1)

    # 5. 5,000원 입금
    print("\n=== 5,000원 입금 ===")
    deposit_uc.execute(DepositCommand(account_id=1, amount=5_000))
    print_balance(get_balance_uc, 1)

    # 6. 과도한 출금 시도
    print("\n=== 잔액보다 많은 출금 시도 (예외) ===")
    try:
        withdraw_uc.execute(WithdrawCommand(account_id=1, amount=20_000))
    except ValueError as e:
        print(f"예상대로 실패: {e}")

    print("\n=== 최종 잔액 ===")
    print_balance(get_balance_uc, 1)


def print_balance(get_balance_uc: GetBalanceUseCase, account_id: int) -> None:
    try:
        balance = get_balance_uc.execute(GetBalanceQuery(account_id=account_id))
    except AccountNotFound as e:
        print(str(e))
        return
    print(f"계좌 {account_id} 잔액: {balance:,}원")


if __name__ == "__main__":
    run_demo()
