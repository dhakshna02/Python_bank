from enum import Enum

class TransactionStatus(Enum):
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class TransactionType(Enum):
    DEPOSIT = "DEPOSIT"
    WITHDRAW = "WITHDRAW"
    BANK_TRANSFER = "BANK_TRANSFER"


class TransactionFlow(Enum):
    CREDIT = "CREDIT"
    DEBIT = "DEBIT"