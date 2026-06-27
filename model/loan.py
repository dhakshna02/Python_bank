class Loan:

    def __init__(
        self,
        loan_id,
        loan_balance,
        approved_at,
        approved_loan_amount,
        asset_verifier_id,
        collateral_status,
        customer_loan_decision,
        emi,
        financial_analyst_id,
        interest_rate,
        loan_status,
        loan_type,
        months,
        requested_loan_amount,
        risk_rating,
        customer_id,
        loan_verifier
    ):
        self.__loan_id = loan_id
        self.__loan_balance = loan_balance
        self.__approved_at = approved_at
        self.__approved_loan_amount = approved_loan_amount
        self.__asset_verifier_id = asset_verifier_id
        self.__collateral_status = collateral_status
        self.__customer_loan_decision = customer_loan_decision
        self.__emi = emi
        self.__financial_analyst_id = financial_analyst_id
        self.__interest_rate = interest_rate
        self.__loan_status = loan_status
        self.__loan_type = loan_type
        self.__months = months
        self.__requested_loan_amount = requested_loan_amount
        self.__risk_rating = risk_rating
        self.__customer_id = customer_id
        self.__loan_verifier = loan_verifier

    @property
    def loan_id(self):
        return self.__loan_id

    @property
    def loan_balance(self):
        return self.__loan_balance

    @property
    def approved_at(self):
        return self.__approved_at

    @property
    def approved_loan_amount(self):
        return self.__approved_loan_amount

    @property
    def asset_verifier_id(self):
        return self.__asset_verifier_id

    @property
    def collateral_status(self):
        return self.__collateral_status

    @property
    def customer_loan_decision(self):
        return self.__customer_loan_decision

    @property
    def emi(self):
        return self.__emi

    @property
    def financial_analyst_id(self):
        return self.__financial_analyst_id

    @property
    def interest_rate(self):
        return self.__interest_rate

    @property
    def loan_status(self):
        return self.__loan_status

    @property
    def loan_type(self):
        return self.__loan_type

    @property
    def months(self):
        return self.__months

    @property
    def requested_loan_amount(self):
        return self.__requested_loan_amount

    @property
    def risk_rating(self):
        return self.__risk_rating

    @property
    def customer_id(self):
        return self.__customer_id

    @property
    def loan_verifier(self):
        return self.__loan_verifier

    @loan_balance.setter
    def loan_balance(self, v):
        self.__loan_balance = v

    @approved_at.setter
    def approved_at(self, v):
        self.__approved_at = v

    @approved_loan_amount.setter
    def approved_loan_amount(self, v):
        self.__approved_loan_amount = v

    @asset_verifier_id.setter
    def asset_verifier_id(self, v):
        self.__asset_verifier_id = v

    @collateral_status.setter
    def collateral_status(self, v):
        self.__collateral_status = v

    @customer_loan_decision.setter
    def customer_loan_decision(self, v):
        self.__customer_loan_decision = v

    @emi.setter
    def emi(self, v):
        self.__emi = v

    @financial_analyst_id.setter
    def financial_analyst_id(self, v):
        self.__financial_analyst_id = v

    @interest_rate.setter
    def interest_rate(self, v):
        self.__interest_rate = v

    @loan_status.setter
    def loan_status(self, v):
        self.__loan_status = v

    @loan_type.setter
    def loan_type(self, v):
        self.__loan_type = v

    @months.setter
    def months(self, v):
        self.__months = v

    @requested_loan_amount.setter
    def requested_loan_amount(self, v):
        self.__requested_loan_amount = v

    @risk_rating.setter
    def risk_rating(self, v):
        self.__risk_rating = v

    @customer_id.setter
    def customer_id(self, v):
        self.__customer_id = v

    @loan_verifier.setter
    def loan_verifier(self, v):
        self.__loan_verifier = v

    def display(self):
        print(f"\n── Loan Details ──")
        print(f"Loan ID                : {self.__loan_id}")
        print(f"Requested Amount       : ₹{self.__requested_loan_amount}")
        print(f"Approved Amount        : ₹{self.__approved_loan_amount}")
        print(f"Loan Balance           : ₹{self.__loan_balance}")
        print(f"Interest Rate          : {self.__interest_rate}%")
        print(f"EMI                    : ₹{self.__emi}")
        print(f"Months                 : {self.__months}")
        print(f"Loan Type              : {self.__loan_type}")
        print(f"Loan Status            : {self.__loan_status}")
        print(f"Risk Rating            : {self.__risk_rating}")
        print(f"Collateral Status      : {self.__collateral_status}")
        print(f"Customer Decision      : {self.__customer_loan_decision}")
        print(f"Customer ID            : {self.__customer_id}")
        print(f"Asset Verifier ID      : {self.__asset_verifier_id}")
        print(f"Financial Analyst ID   : {self.__financial_analyst_id}")
        print(f"Loan Verifier          : {self.__loan_verifier}")
        print(f"Approved Date          : {self.__approved_at}")