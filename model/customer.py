class Customer:

    def __init__(
        self,
        customer_id,
        date_of_birth,
        address,
        address_proof,
        annual_income,
        gender,
        identity_proof,
        income_certificate,
        mail_id,
        mobile_no,
        name,
        occupation,
        pan_no,
        photograph,
        signature,
        user_id
    ):
        self.__customer_id = customer_id
        self.__date_of_birth = date_of_birth
        self.__address = address
        self.__address_proof = address_proof
        self.__annual_income = annual_income
        self.__gender = gender
        self.__identity_proof = identity_proof
        self.__income_certificate = income_certificate
        self.__mail_id = mail_id
        self.__mobile_no = mobile_no
        self.__name = name
        self.__occupation = occupation
        self.__pan_no = pan_no
        self.__photograph = photograph
        self.__signature = signature
        self.__user_id = user_id

    @property
    def customer_id(self):
        return self.__customer_id

    @property
    def date_of_birth(self):
        return self.__date_of_birth

    @property
    def address(self):
        return self.__address

    @property
    def address_proof(self):
        return self.__address_proof

    @property
    def annual_income(self):
        return self.__annual_income

    @property
    def gender(self):
        return self.__gender

    @property
    def identity_proof(self):
        return self.__identity_proof

    @property
    def income_certificate(self):
        return self.__income_certificate

    @property
    def mail_id(self):
        return self.__mail_id

    @property
    def mobile_no(self):
        return self.__mobile_no

    @property
    def name(self):
        return self.__name

    @property
    def occupation(self):
        return self.__occupation

    @property
    def pan_no(self):
        return self.__pan_no

    @property
    def photograph(self):
        return self.__photograph

    @property
    def signature(self):
        return self.__signature

    @property
    def user_id(self):
        return self.__user_id

    @date_of_birth.setter
    def date_of_birth(self, v):
        self.__date_of_birth = v

    @address.setter
    def address(self, v):
        self.__address = v

    @address_proof.setter
    def address_proof(self, v):
        self.__address_proof = v

    @annual_income.setter
    def annual_income(self, v):
        self.__annual_income = v

    @gender.setter
    def gender(self, v):
        self.__gender = v

    @identity_proof.setter
    def identity_proof(self, v):
        self.__identity_proof = v

    @income_certificate.setter
    def income_certificate(self, v):
        self.__income_certificate = v

    @mail_id.setter
    def mail_id(self, v):
        self.__mail_id = v

    @mobile_no.setter
    def mobile_no(self, v):
        self.__mobile_no = v

    @name.setter
    def name(self, v):
        self.__name = v

    @occupation.setter
    def occupation(self, v):
        self.__occupation = v

    @pan_no.setter
    def pan_no(self, v):
        self.__pan_no = v

    @photograph.setter
    def photograph(self, v):
        self.__photograph = v

    @signature.setter
    def signature(self, v):
        self.__signature = v

    @user_id.setter
    def user_id(self, v):
        self.__user_id = v

    def display(self):
        print(f"\n── Customer Details ──")
        print(f"Customer ID      : {self.__customer_id}")
        print(f"Name             : {self.__name}")
        print(f"DOB              : {self.__date_of_birth}")
        print(f"Gender           : {self.__gender}")
        print(f"Mobile No        : {self.__mobile_no}")
        print(f"Mail ID          : {self.__mail_id}")
        print(f"PAN No           : {self.__pan_no}")
        print(f"Occupation       : {self.__occupation}")
        print(f"Annual Income    : ₹{self.__annual_income}")
        print(f"Address          : {self.__address}")
        print(f"Address Proof    : {self.__address_proof}")
        print(f"Identity Proof   : {self.__identity_proof}")
        print(f"Income Cert      : {self.__income_certificate}")
        print(f"Photograph       : {self.__photograph}")
        print(f"Signature        : {self.__signature}")
        print(f"User ID          : {self.__user_id}")