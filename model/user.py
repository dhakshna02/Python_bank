class User:

    def __init__(
        self,
        user_id,
        created_at,
        updated_at,
        password,
        role,
        user_name
    ):
        self.__user_id = user_id
        self.__created_at = created_at
        self.__updated_at = updated_at
        self.__password = password
        self.__role = role
        self.__user_name = user_name

    @property
    def user_id(self):
        return self.__user_id

    @property
    def created_at(self):
        return self.__created_at

    @property
    def updated_at(self):
        return self.__updated_at

    @property
    def password(self):
        return self.__password

    @property
    def role(self):
        return self.__role

    @property
    def user_name(self):
        return self.__user_name

    @created_at.setter
    def created_at(self, v):
        self.__created_at = v

    @updated_at.setter
    def updated_at(self, v):
        self.__updated_at = v

    @password.setter
    def password(self, v):
        self.__password = v

    @role.setter
    def role(self, v):
        self.__role = v

    @user_name.setter
    def user_name(self, v):
        self.__user_name = v

    def display(self):
        print(f"\n── User Details ──")
        print(f"User ID     : {self.__user_id}")
        print(f"Username    : {self.__user_name}")
        print(f"Role        : {self.__role}")
        print(f"Created At  : {self.__created_at}")
        print(f"Updated At  : {self.__updated_at}")