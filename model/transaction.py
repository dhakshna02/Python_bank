class Transaction:

    def __init__(
        self,
        transaction_id,
        ifsc,
        amount,
        balance_after_transaction,
        created_at,
        destination_account,
        remarks,
        transaction_status,
        transaction_type,
        transaction_flow,
        source_account
    ):
        self.__transaction_id = transaction_id
        self.__ifsc = ifsc
        self.__amount = amount
        self.__balance_after_transaction = balance_after_transaction
        self.__created_at = created_at
        self.__destination_account = destination_account
        self.__remarks = remarks
        self.__transaction_status = transaction_status
        self.__transaction_type = transaction_type
        self.__transaction_flow = transaction_flow
        self.__source_account = source_account

    @property
    def transaction_id(self):
        return self.__transaction_id

    @property
    def ifsc(self):
        return self.__ifsc

    @property
    def amount(self):
        return self.__amount

    @property
    def balance_after_transaction(self):
        return self.__balance_after_transaction

    @property
    def created_at(self):
        return self.__created_at

    @property
    def destination_account(self):
        return self.__destination_account

    @property
    def remarks(self):
        return self.__remarks

    @property
    def transaction_status(self):
        return self.__transaction_status

    @property
    def transaction_type(self):
        return self.__transaction_type

    @property
    def transaction_flow(self):
        return self.__transaction_flow

    @property
    def source_account(self):
        return self.__source_account

    @ifsc.setter
    def ifsc(self, v):
        self.__ifsc = v

    @amount.setter
    def amount(self, v):
        self.__amount = v

    @balance_after_transaction.setter
    def balance_after_transaction(self, v):
        self.__balance_after_transaction = v

    @created_at.setter
    def created_at(self, v):
        self.__created_at = v

    @destination_account.setter
    def destination_account(self, v):
        self.__destination_account = v

    @remarks.setter
    def remarks(self, v):
        self.__remarks = v

    @transaction_status.setter
    def transaction_status(self, v):
        self.__transaction_status = v

    @transaction_type.setter
    def transaction_type(self, v):
        self.__transaction_type = v

    @transaction_flow.setter
    def transaction_flow(self, v):
        self.__transaction_flow = v

    @source_account.setter
    def source_account(self, v):
        self.__source_account = v

    def display(self):
        print(f"\n── Transaction Details ──")
        print(f"Transaction ID           : {self.__transaction_id}")
        print(f"Amount                   : ₹{self.__amount}")
        print(f"Balance After Transaction: ₹{self.__balance_after_transaction}")
        print(f"Created At               : {self.__created_at}")
        print(f"Transaction Type         : {self.__transaction_type}")
        print(f"Transaction Flow         : {self.__transaction_flow}")
        print(f"Transaction Status       : {self.__transaction_status}")
        print(f"Source Account           : {self.__source_account}")
        print(f"Destination Account      : {self.__destination_account}")
        print(f"IFSC                     : {self.__ifsc}")
        print(f"Remarks                  : {self.__remarks}")