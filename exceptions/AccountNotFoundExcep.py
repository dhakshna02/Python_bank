class AccountNotFoundException(Exception):

    def __init__(self):

        super().__init__(
            "Account does not exist or is not active"
        )