class Remark:

    def __init__(
        self,
        remark_id,
        remarks,
        role,
        account_id=None,
        loan_id=None,
        remark_status=None
    ):
        self.__remark_id = remark_id
        self.__remarks = remarks
        self.__role = role
        self.__account_id = account_id
        self.__loan_id = loan_id
        self.__remark_status = remark_status

    @property
    def remark_id(self):
        return self.__remark_id

    @property
    def remarks(self):
        return self.__remarks

    @property
    def role(self):
        return self.__role

    @property
    def account_id(self):
        return self.__account_id

    @property
    def loan_id(self):
        return self.__loan_id

    @property
    def remark_status(self):
        return self.__remark_status

    @remarks.setter
    def remarks(self, v):
        self.__remarks = v

    @role.setter
    def role(self, v):
        self.__role = v

    @account_id.setter
    def account_id(self, v):
        self.__account_id = v

    @loan_id.setter
    def loan_id(self, v):
        self.__loan_id = v

    @remark_status.setter
    def remark_status(self, v):
        self.__remark_status = v

    def display(self):
        print(f"\n── Remark Details ──")
        print(f"Remark ID      : {self.__remark_id}")
        print(f"Remarks        : {self.__remarks}")
        print(f"Role           : {self.__role}")
        print(f"Account ID     : {self.__account_id}")
        print(f"Loan ID        : {self.__loan_id}")
        print(f"Remark Status  : {self.__remark_status}")