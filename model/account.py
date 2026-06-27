class Account:

    def __init__(
        self,
        account_id,
        customer_id,
        account_verified_by_employee=None,
        account_verified_date=None,
        open_date=None,
        balance=0.0,
        account_status=None,
        account_opening_status=None,
        account_type=None,
        account_branch=None,
        ifsc=None
    ):
        self.__account_id = account_id
        self.__customer_id = customer_id
        self.__account_verified_by_employee = account_verified_by_employee
        self.__account_verified_date = account_verified_date
        self.__open_date = open_date
        self.__balance = balance
        self.__account_status = account_status
        self.__account_opening_status = account_opening_status
        self.__account_type = account_type
        self.__account_branch = account_branch
        self.__ifsc = ifsc

    # Getters

    @property
    def account_id(self):
        return self.__account_id

    @property
    def customer_id(self):
        return self.__customer_id

    @property
    def account_verified_by_employee(self):
        return self.__account_verified_by_employee

    @property
    def account_verified_date(self):
        return self.__account_verified_date

    @property
    def open_date(self):
        return self.__open_date

    @property
    def balance(self):
        return self.__balance

    @property
    def account_status(self):
        return self.__account_status

    @property
    def account_opening_status(self):
        return self.__account_opening_status

    @property
    def account_type(self):
        return self.__account_type

    @property
    def account_branch(self):
        return self.__account_branch

    @property
    def ifsc(self):
        return self.__ifsc

    # Setters

    @customer_id.setter
    def customer_id(self, value):
        self.__customer_id = value

    @account_verified_by_employee.setter
    def account_verified_by_employee(self, value):
        self.__account_verified_by_employee = value

    @account_verified_date.setter
    def account_verified_date(self, value):
        self.__account_verified_date = value

    @open_date.setter
    def open_date(self, value):
        self.__open_date = value

    @balance.setter
    def balance(self, value):
        self.__balance = value

    @account_status.setter
    def account_status(self, value):
        self.__account_status = value

    @account_opening_status.setter
    def account_opening_status(self, value):
        self.__account_opening_status = value

    @account_type.setter
    def account_type(self, value):
        self.__account_type = value

    @account_branch.setter
    def account_branch(self, value):
        self.__account_branch = value

    @ifsc.setter
    def ifsc(self, value):
        self.__ifsc = value

    def display(self):
        print("\n── Account Details ──")
        print(f"Account ID                : {self.__account_id}")
        print(f"Customer ID               : {self.__customer_id}")
        print(f"Verified By Employee      : {self.__account_verified_by_employee}")
        print(f"Verified Date             : {self.__account_verified_date}")
        print(f"Open Date                 : {self.__open_date}")
        print(f"Balance                   : {self.__balance}")
        print(f"Account Status            : {self.__account_status}")
        print(f"Opening Status            : {self.__account_opening_status}")
        print(f"Account Type              : {self.__account_type}")
        print(f"Branch                    : {self.__account_branch}")
        print(f"IFSC                      : {self.__ifsc}")