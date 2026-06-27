import re
from datetime import datetime
from util.ageCalculator import AgeValidator


class AuthView:

# shows the login page
    @staticmethod
    def show_main_menu() -> str:
        print("\n=================================")
        print("     WELCOME TO MAVERICKS BANK")
        print("=================================")
        print("1. Login")
        print("2. Signup")
        print("3. Exit")
        return input("Enter Choice : ")

    @staticmethod
    def get_login_credentials() -> tuple[str, str]:
        print("\n===== LOGIN =====")
        username = input("Enter Username : ")
        password = input("Enter Password : ")
        return username, password

    @staticmethod
    def show_login_success(username: str, role: str) -> None:
        print("\nLogin Successful")
        print(f"Welcome {username}")
        print(f"Role : {role}")

    @staticmethod
    def show_login_failed(reason: str) -> None:
        print(f"\n{reason}")

    @staticmethod
    def get_signup_data() -> dict:
        print("\n===== CUSTOMER SIGNUP =====")

        while True:
            name = input("Enter Name : ")
            if re.fullmatch(r"^[A-Za-z ]{3,50}$", name):
                break
            print("Invalid Name. Enter only alphabets.")

        while True:
            mobile_no = input("Enter Mobile Number : ")
            if re.fullmatch(r"^[6-9]\d{9}$", mobile_no):
                break
            print("Invalid Mobile Number")

        while True:
            mail_id = input("Enter Mail Id : ")
            if re.fullmatch(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$", mail_id):
                break
            print("Invalid Email")

        address = input("Enter Address : ")

        while True:
            dob_str = input("Enter DOB (YYYY-MM-DD) : ")
            if not re.fullmatch(r"^\d{4}-\d{2}-\d{2}$", dob_str):
                print("Invalid DOB Format")
                continue
            try:
                dob = datetime.strptime(dob_str, "%Y-%m-%d").date()
            except ValueError:
                print("Invalid Date")
                continue
            if not AgeValidator.is_age_greater_than_18(dob):
                print("Customer must be at least 18 years old")
                continue
            break

        while True:
            gender = input("Enter Gender (MALE/FEMALE/TRANSGENDER) : ").upper()
            if gender in ["MALE", "FEMALE", "TRANSGENDER"]:
                break
            print("Invalid Gender")

        occupation = input("Enter Occupation : ")

        while True:
            try:
                annual_income = float(input("Enter Annual Income : "))
                if annual_income > 0:
                    break
                print("Income must be greater than zero")
            except ValueError:
                print("Enter Valid Income")

        username = input("Enter Username : ")

        while True:
            password = input("Enter Password : ")
            if re.fullmatch(
                r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,}$",
                password
            ):
                break
            print("Password must contain uppercase, lowercase, digit and special character")

        return dict(
            name=name, mobile_no=mobile_no, mail_id=mail_id,
            address=address, dob=dob, gender=gender,
            occupation=occupation, annual_income=annual_income,
            username=username, password=password
        )

    @staticmethod
    def show_signup_success(user_id: int) -> None:
        print("\nCustomer Registered Successfully")
        print(f"Generated User ID : {user_id}")

    @staticmethod
    def show_error(msg: str) -> None:
        print(f"Error : {msg}")

    @staticmethod
    def show_goodbye() -> None:
        print("\nThank You For Using Mavericks Bank")
