class Beneficiary:

    def __init__(
        self,
        beneficiary_id,
        ifsc,
        account_number,
        payee_name,
        customer_id
    ):
        self.__beneficiary_id = beneficiary_id
        self.__ifsc = ifsc
        self.__account_number = account_number
        self.__payee_name = payee_name
        self.__customer_id = customer_id

    # Getters

    @property
    def beneficiary_id(self):
        return self.__beneficiary_id

    @property
    def ifsc(self):
        return self.__ifsc

    @property
    def account_number(self):
        return self.__account_number

    @property
    def payee_name(self):
        return self.__payee_name

    @property
    def customer_id(self):
        return self.__customer_id

    # Setters

    @ifsc.setter
    def ifsc(self, value):
        self.__ifsc = value

    @account_number.setter
    def account_number(self, value):
        self.__account_number = value

    @payee_name.setter
    def payee_name(self, value):
        self.__payee_name = value

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value

    def display(self):
        print("\n── Beneficiary Details ──")
        print(f"Beneficiary ID : {self.__beneficiary_id}")
        print(f"Payee Name     : {self.__payee_name}")
        print(f"Account Number : {self.__account_number}")
        print(f"IFSC           : {self.__ifsc}")
        print(f"Customer ID    : {self.__customer_id}")