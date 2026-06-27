from decimal import Decimal


class BeneficiaryView:

    @staticmethod
    def get_add_input() -> tuple:
        print("\n===== ADD BENEFICIARY =====")
        print("1. Within Bank")
        print("2. Outside Bank")
        choice = input("Enter Choice : ")

        if choice == "1":
            account_number = int(input("Enter Account Number : "))
            return "internal", account_number, None, None

        if choice == "2":
            account_number = int(input("Enter Account Number : "))
            ifsc = input("Enter IFSC Code : ").upper()
            payee_name = input("Enter Payee Name : ")
            return "external", account_number, ifsc, payee_name

        return "invalid", None, None, None

    @staticmethod
    def show_beneficiaries(beneficiaries: list[dict]) -> None:
        if not beneficiaries:
            print("\nNo Beneficiaries Found")
            return
        print("\n===== BENEFICIARIES =====")
        for b in beneficiaries:
            print("\n------------------------")
            print(f"Beneficiary ID : {b['id']}")
            print(f"Payee Name     : {b['payee_name']}")
            print(f"Account Number : {b['account_number']}")
            print(f"IFSC           : {b['ifsc']}")

    @staticmethod
    def show_success(msg: str) -> None:
        print(f"\n{msg}")

    @staticmethod
    def show_error(msg: str) -> None:
        print(f"Error : {msg}")


class LoanView:

    @staticmethod
    def get_loan_type() -> str | None:
        print("\nSelect Loan Type")
        print("1. Personal Loan")
        print("2. Home Loan")
        print("3. Vehicle Loan")
        print("4. Gold Loan")
        print("5. Business Loan")
        print("0. Back")
        mapping = {"1": "PERSONAL", "2": "HOME", "3": "VEHICLE",
                   "4": "GOLD", "5": "BUSINESS"}
        while True:
            c = input("Enter Choice : ")
            if c == "0":
                return None
            if c in mapping:
                return mapping[c]
            print("Invalid Choice")

    @staticmethod
    def get_amount_and_months() -> tuple[Decimal, int]:
        while True:
            try:
                amount = Decimal(input("Enter Requested Loan Amount : "))
                if amount > 0:
                    break
                print("Amount must be greater than zero.")
            except Exception:
                print("Enter Valid Amount")

        while True:
            try:
                months = int(input("Enter Loan Tenure (Months) : "))
                if months > 0:
                    return amount, months
                print("Invalid Months")
            except Exception:
                print("Enter Valid Months")

    @staticmethod
    def get_collateral_input() -> dict:
        print("\nCollateral Type")
        mapping = {"1": "PROPERTY", "2": "GOLD", "3": "VEHICLE",
                   "4": "FD", "5": "SHARES"}
        print("1. Property\n2. Gold\n3. Vehicle\n4. FD\n5. Shares")
        while True:
            c = input("Enter Choice : ")
            if c in mapping:
                ctype = mapping[c]
                break
            print("Invalid Choice")

        name = input("Enter Collateral Name : ")
        address = input("Enter Collateral Address : ")

        while True:
            try:
                value = Decimal(input("Enter Collateral Value : "))
                if value > 0:
                    break
                print("Invalid Value")
            except Exception:
                print("Enter Valid Value")

        document = input("Enter Collateral Document : ")
        return {"type": ctype, "name": name, "address": address,
                "value": value, "document": document}

    @staticmethod
    def show_loan_applied() -> None:
        print("\nLoan Applied Successfully")
        print("Loan Status : PENDING")

    @staticmethod
    def show_approved_loans(loans: list[dict]) -> None:
        if not loans:
            print("\nNo Approved Loans Found")
            return
        print("\n========== APPROVED LOANS ==========")
        for l in loans:
            print(f"\nLoan ID : {l['id']}")
            print(f"Loan Type : {l['loan_type']}")
            print(f"Requested Amount : ₹{l['requested_loan_amount']}")
            print(f"Approved Amount : ₹{l['approved_loan_amount']}")
            print(f"Interest Rate : {l['intrest_rate']} %")
            print(f"Months : {l['months']}")
            print(f"EMI : ₹{l['emi']}")
            print(f"Status : {l['loan_status']}")
            print("--------------------------------")

    @staticmethod
    def get_loan_decision(loans: list[dict]) -> tuple[int, str] | None:
        while True:
            loan_id = int(input("\nEnter Loan ID (0 to Back): "))
            if loan_id == 0:
                return None
            if any(l["id"] == loan_id for l in loans):
                break
            print("Invalid Loan ID")
        print("\n1. Accept Loan\n2. Reject Loan\n0. Back")
        choice = input("Enter Choice : ")
        return loan_id, choice

    @staticmethod
    def show_loan_accepted(amount: Decimal, balance: Decimal) -> None:
        print("\nLoan Accepted Successfully")
        print(f"₹{amount} credited successfully.")
        print(f"Updated Balance : ₹{balance}")

    @staticmethod
    def show_pending_loans(loans: list[dict]) -> None:
        if not loans:
            print("No Assigned Loans")
            return
        print("\n========== ASSIGNED LOANS ==========")
        for l in loans:
            print(
                f"Loan ID : {l['id']} | "
                f"Customer : {l['name']} | "
                f"Loan Type : {l['loan_type']} | "
                f"Requested : ₹{l['requested_loan_amount']}"
            )

    @staticmethod
    def show_loan_details(details: dict) -> None:
        print("\n========== CUSTOMER DETAILS ==========")
        print(f"Name            : {details['name']}")
        print(f"Mobile          : {details['mobile_no']}")
        print(f"Email           : {details['mail_id']}")
        print(f"Occupation      : {details['occupation']}")
        print(f"Annual Income   : ₹{details['annual_income']}")
        print(f"Address         : {details['address']}")
        print(f"PAN             : {details['pan_no']}")
        print(f"Gender          : {details['gender']}")
        print("\n========== LOAN DETAILS ==========")
        print(f"Loan Type       : {details['loan_type']}")
        print(f"Requested Amount: ₹{details['requested_loan_amount']}")
        print(f"Months          : {details['months']}")
        print(f"Loan Status     : {details['loan_status']}")
        print(f"Collateral      : {details['collatral_status']}")

    @staticmethod
    def show_collaterals(collaterals: list[dict]) -> None:
        if not collaterals:
            print("\nNo Collateral")
            return
        print("\n========== COLLATERAL ==========")
        for c in collaterals:
            print(f"\nName    : {c['collataralname']}")
            print(f"Type    : {c['collatral_type']}")
            print(f"Value   : ₹{c['collatral_valye']}")
            print(f"Address : {c['collatral_address']}")

    @staticmethod
    def get_approval_input(loans: list[dict]) -> tuple[int, str] | None:
        while True:
            loan_id = int(input("\nEnter Loan ID (0 to Back) : "))
            if loan_id == 0:
                return None
            if any(l["id"] == loan_id for l in loans):
                break
            print("Invalid Loan ID")
        print("\n========== ACTION ==========")
        print("1. Approve Loan\n2. Reject Loan\n0. Back")
        choice = input("Enter Choice : ")
        return loan_id, choice

    @staticmethod
    def get_approve_details() -> tuple[Decimal, Decimal]:
        print("\n========== APPROVE LOAN ==========")
        while True:
            try:
                amount = Decimal(input("Enter Approved Loan Amount : "))
                if amount > 0:
                    break
                print("Amount should be greater than zero.")
            except Exception:
                print("Enter Valid Amount")

        while True:
            try:
                rate = Decimal(input("Enter Interest Rate (%) : "))
                if rate > 0:
                    return amount, rate
                print("Rate should be greater than zero.")
            except Exception:
                print("Enter Valid Interest Rate")

    @staticmethod
    def show_loan_approved(amount: Decimal, rate: Decimal,
                           months: int, emi: Decimal) -> None:
        print("\n========== LOAN APPROVED ==========")
        print(f"Approved Amount : ₹{amount}")
        print(f"Interest Rate   : {rate}%")
        print(f"Loan Period     : {months} Months")
        print(f"Monthly EMI     : ₹{emi}")

    @staticmethod
    def confirm_rejection(entity: str = "loan") -> bool:
        while True:
            print(f"Are you sure you want to reject this {entity}?")
            print("1. Yes\n2. No")
            c = input("Enter Choice : ")
            if c == "1":
                return True
            if c == "2":
                return False
            print("Invalid Choice")

    @staticmethod
    def show_pending_unassigned_loans(loans: list[dict]) -> None:
        if not loans:
            print("No Pending Loan Requests")
            return
        print("\n===== PENDING LOAN REQUESTS =====")
        for l in loans:
            print(
                f"Loan ID : {l['id']} | "
                f"Customer ID : {l['customers_id']} | "
                f"Loan Type : {l['loan_type']} | "
                f"Requested Amount : ₹{l['requested_loan_amount']}"
            )

    @staticmethod
    def get_loan_allocation_input(managers: list[dict]) -> tuple[int, int]:
        loan_id = int(input("\nEnter Loan ID To Allocate : "))
        print("\n===== AVAILABLE MANAGERS =====")
        for m in managers:
            print(
                f"Employee ID : {m['id']} | "
                f"Name : {m['name']} | "
                f"Designation : {m['designation']}"
            )
        manager_id = int(input("\nEnter Manager Employee ID : "))
        return loan_id, manager_id


class EmployeeAdminView:

    DESIGNATION_MAP = {
        "1": "CLERK", "2": "OFFICER", "3": "ASSISTANT_MANAGER",
        "4": "DEPUTY_MANAGER", "5": "MANAGER", "6": "SENIOR_MANAGER",
        "7": "BRANCH_MANAGER", "8": "FINACIAL_ANALYST", "9": "ASSET_VERIFIER"
    }

    @staticmethod
    def get_create_employee_input() -> dict:
        import re
        print("\n===== CREATE EMPLOYEE =====")
        while True:
            name = input("Enter Employee Name : ")
            if re.fullmatch(r"^[A-Za-z ]{3,50}$", name):
                break
            print("Invalid Name")

        while True:
            mob_no = input("Enter Mobile Number : ")
            if re.fullmatch(r"^[6-9]\d{9}$", mob_no):
                break
            print("Invalid Mobile Number")

        while True:
            email = input("Enter Email : ")
            if re.fullmatch(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$", email):
                break
            print("Invalid Email")

        print("\nSelect Designation")
        print("1. Clerk\n2. Officer\n3. Assistant Manager\n4. Deputy Manager")
        print("5. Manager\n6. Senior Manager\n7. Branch Manager")
        print("8. Financial Analyst\n9. Asset Verifier")
        while True:
            c = input("Enter Choice : ")
            if c in EmployeeAdminView.DESIGNATION_MAP:
                designation = EmployeeAdminView.DESIGNATION_MAP[c]
                break
            print("Invalid Choice")

        username = input("Enter Username : ")
        password = input("Enter Password : ")
        return dict(name=name, mob_no=mob_no, email=email,
                    designation=designation, username=username, password=password)

    @staticmethod
    def show_employee_created(user_id: int) -> None:
        print("\nEmployee Created Successfully")
        print(f"Employee User ID : {user_id}")

    @staticmethod
    def show_error(msg: str) -> None:
        print(f"Error : {msg}")
