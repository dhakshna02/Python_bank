from repository.beneficiary_repository import BeneficiaryRepository
from repository.account_repository import AccountRepository
from exceptions.AccountNotFoundExcep import AccountNotFoundException


class BeneficiaryService:

    @staticmethod
    def add_internal(customer_id: int, account_number: int) -> None:
        account = AccountRepository.find_by_id(account_number)
        if not account:
            raise AccountNotFoundException()
        # Fetch name and ifsc for internal account
        details = BeneficiaryRepository.find_by_account_id(account_number)
        if not details:
            raise AccountNotFoundException()
        BeneficiaryRepository.create(
            details["ifsc"], account_number, details["name"], customer_id
        )

    @staticmethod
    def add_external(customer_id: int, account_number: int,
                     ifsc: str, payee_name: str) -> None:
        BeneficiaryRepository.create(ifsc, account_number, payee_name, customer_id)

    @staticmethod
    def get_all(customer_id: int) -> list[dict]:
        return BeneficiaryRepository.find_all_by_customer(customer_id)

    @staticmethod
    def get_internal(customer_id: int) -> list[dict]:
        return BeneficiaryRepository.find_internal_by_customer(customer_id)

    @staticmethod
    def get_external(customer_id: int) -> list[dict]:
        return BeneficiaryRepository.find_external_by_customer(customer_id)
