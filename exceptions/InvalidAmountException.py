

class InvalidAmountException(Exception):

    def __init__(self):

        super().__init__(
            "Check the Amount"
        )