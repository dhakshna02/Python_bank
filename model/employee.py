class Employee:

    def __init__(
        self,
        employee_id,
        designation,
        email,
        mob_no,
        name,
        user_id
    ):
        self.__employee_id = employee_id
        self.__designation = designation
        self.__email = email
        self.__mob_no = mob_no
        self.__name = name
        self.__user_id = user_id

    @property
    def employee_id(self):
        return self.__employee_id

    @property
    def designation(self):
        return self.__designation

    @property
    def email(self):
        return self.__email

    @property
    def mob_no(self):
        return self.__mob_no

    @property
    def name(self):
        return self.__name

    @property
    def user_id(self):
        return self.__user_id

    @designation.setter
    def designation(self, v):
        self.__designation = v

    @email.setter
    def email(self, v):
        self.__email = v

    @mob_no.setter
    def mob_no(self, v):
        self.__mob_no = v

    @name.setter
    def name(self, v):
        self.__name = v

    @user_id.setter
    def user_id(self, v):
        self.__user_id = v

    def display(self):
        print(f"\n── Employee Details ──")
        print(f"Employee ID : {self.__employee_id}")
        print(f"Name        : {self.__name}")
        print(f"Designation : {self.__designation}")
        print(f"Email       : {self.__email}")
        print(f"Mobile No   : {self.__mob_no}")
        print(f"User ID     : {self.__user_id}")