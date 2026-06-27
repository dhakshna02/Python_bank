from datetime import date


class AgeValidator:

    @staticmethod
    def is_age_greater_than_18(dob):

        today = date.today()

        age = (
            today.year
            - dob.year
            - (
                (today.month, today.day)
                <
                (dob.month, dob.day)
            )
        )

        return age >= 18