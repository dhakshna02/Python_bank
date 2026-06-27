class Collateral:

    def __init__(
        self,
        collateral_id,
        collateral_name,
        collateral_address,
        collateral_type,
        collateral_value,
        loan_id,
        collateral_document
    ):
        self.__collateral_id = collateral_id
        self.__collateral_name = collateral_name
        self.__collateral_address = collateral_address
        self.__collateral_type = collateral_type
        self.__collateral_value = collateral_value
        self.__loan_id = loan_id
        self.__collateral_document = collateral_document

    @property
    def collateral_id(self):
        return self.__collateral_id

    @property
    def collateral_name(self):
        return self.__collateral_name

    @property
    def collateral_address(self):
        return self.__collateral_address

    @property
    def collateral_type(self):
        return self.__collateral_type

    @property
    def collateral_value(self):
        return self.__collateral_value

    @property
    def loan_id(self):
        return self.__loan_id

    @property
    def collateral_document(self):
        return self.__collateral_document

    @collateral_name.setter
    def collateral_name(self, v):
        self.__collateral_name = v

    @collateral_address.setter
    def collateral_address(self, v):
        self.__collateral_address = v

    @collateral_type.setter
    def collateral_type(self, v):
        self.__collateral_type = v

    @collateral_value.setter
    def collateral_value(self, v):
        self.__collateral_value = v

    @loan_id.setter
    def loan_id(self, v):
        self.__loan_id = v

    @collateral_document.setter
    def collateral_document(self, v):
        self.__collateral_document = v

    def display(self):
        print(f"\n── Collateral Details ──")
        print(f"Collateral ID       : {self.__collateral_id}")
        print(f"Collateral Name     : {self.__collateral_name}")
        print(f"Collateral Address  : {self.__collateral_address}")
        print(f"Collateral Type     : {self.__collateral_type}")
        print(f"Collateral Value    : ₹{self.__collateral_value}")
        print(f"Loan ID             : {self.__loan_id}")
        print(f"Document            : {self.__collateral_document}")