from decimal import Decimal


class AccountView:

    @staticmethod
    def get_account_type() -> str:
        print("\n===== ACCOUNT OPENING =====")
        while True:
            print("1. Savings Account")
            print("2. Current Account")
            choice = input("Enter Choice : ")
            if choice == "1":
                return "SAVINGS"
            if choice == "2":
                return "CURRENT"
            print("Invalid Choice")

    @staticmethod
    def show_account_created(account_id: int) -> None:
        print("\nAccount Request Submitted Successfully")
        print(f"Request ID : {account_id}")
        print("Waiting for approval")

    @staticmethod
    def show_accounts(accounts: list[dict]) -> None:
        if not accounts:
            print("\nNo Accounts Found")
            return
        print("\n===== MY ACCOUNTS =====")
        for a in accounts:
            print("\n-------------------------")
            print(f"Account ID     : {a['id']}")
            print(f"Account Type   : {a['account_type']}")
            print(f"Account Status : {a['account_status']}")
            print(f"Balance        : ₹{a['balance']}")
            print(f"Branch         : {a['account_branch']}")
            print(f"IFSC           : {a['ifsc']}")

    @staticmethod
    def show_active_accounts(accounts: list[dict]) -> None:
        print("\n===== ACTIVE ACCOUNTS =====")
        for a in accounts:
            print(
                f"Account ID : {a['id']} | "
                f"Type : {a['account_type']} | "
                f"Balance : ₹{a['balance']}"
            )

    @staticmethod
    def get_account_and_amount(prompt_amount: str) -> tuple[int, Decimal]:
        while True:
            try:
                account_id = int(input("\nEnter Account ID : "))
                break
            except ValueError:
                print("Please enter a valid numeric Account ID.")

        while True:
            try:
                amount = Decimal(input(f"Enter {prompt_amount} Amount : "))
                if amount > 0:
                    return account_id, amount
                print("Amount must be greater than zero.")
            except Exception:
                print("Please enter a valid amount.")

    @staticmethod
    def show_deposit_success(amount: Decimal, new_balance: Decimal) -> None:
        print("\nDeposit Successful")
        print(f"Deposited Amount : ₹{amount}")
        print(f"Updated Balance  : ₹{new_balance}")

    @staticmethod
    def show_withdraw_success(amount: Decimal, new_balance: Decimal) -> None:
        print("\nWithdraw Successful")
        print(f"Withdrawn Amount : ₹{amount}")
        print(f"Updated Balance  : ₹{new_balance}")

    @staticmethod
    def show_transactions(transactions: list[dict]) -> None:
        if not transactions:
            print("\nNo Transactions Found")
            return
        print("\n===== TRANSACTION HISTORY =====")
        for t in transactions:
            print("\n-----------------------------------")
            print(f"Transaction ID      : {t['id']}")
            print(f"Date                : {t['created_at']}")
            print(f"Type                : {t['transcation_type']}")
            print(f"Flow                : {t['transcationflow']}")
            print(f"Amount              : ₹{t['amount']}")
            print(f"Balance After Txn   : ₹{t['balance_after_transcation']}")
            print(f"Source Account      : {t['source_account']}")
            print(f"Destination Account : {t['destination_account']}")
            print(f"Status              : {t['transcation_status']}")
            print(f"Remarks             : {t['remarks']}")

    @staticmethod
    def get_transfer_input_within(accounts: list[dict],
                                  beneficiaries: list[dict]) -> tuple | None:
        AccountView.show_active_accounts(accounts)
        while True:
            src = input("\nEnter Source Account ID (0 to go back) : ")
            if src == "0":
                return None
            try:
                src_id = int(src)
                if any(a["id"] == src_id for a in accounts):
                    break
            except ValueError:
                pass
            print("Invalid Source Account")

        if not beneficiaries:
            print("No Internal Beneficiaries Found. Add a beneficiary first.")
            return None

        print("\n===== BENEFICIARIES =====")
        for b in beneficiaries:
            print(
                f"Beneficiary ID : {b['id']} | "
                f"Name : {b['payee_name']} | "
                f"Account : {b['account_number']}"
            )

        while True:
            acc1 = input("\nEnter Beneficiary Account Number (0 to go back) : ")
            if acc1 == "0":
                return None
            acc2 = input("Re-enter Beneficiary Account Number : ")
            if acc1 != acc2:
                print("Account Numbers Do Not Match")
                continue
            if any(str(b["account_number"]) == acc1 for b in beneficiaries):
                break
            print("Beneficiary Not Found")

        src_balance = next(a["balance"] for a in accounts if a["id"] == src_id)
        while True:
            try:
                amount = Decimal(input("Enter Amount (0 to go back) : "))
                if amount == 0:
                    return None
                if amount <= 0:
                    print("Amount must be greater than zero")
                    continue
                if amount > src_balance:
                    print(f"Insufficient Balance. Available: ₹{src_balance}")
                    continue
                break
            except Exception:
                print("Enter Valid Amount")

        remarks = input("Enter Remarks : ")
        return src_id, int(acc1), amount, remarks

    @staticmethod
    def get_transfer_input_outside(accounts: list[dict],
                                   beneficiaries: list[dict]) -> tuple | None:
        AccountView.show_active_accounts(accounts)
        while True:
            src = input("\nEnter Source Account ID (0 to go back) : ")
            if src == "0":
                return None
            try:
                src_id = int(src)
                if any(a["id"] == src_id for a in accounts):
                    break
            except ValueError:
                pass
            print("Invalid Source Account")

        if not beneficiaries:
            print("No External Beneficiaries Found. Add a beneficiary first.")
            return None

        print("\n===== EXTERNAL BENEFICIARIES =====")
        for b in beneficiaries:
            print(
                f"Beneficiary ID : {b['id']} | "
                f"Name : {b['payee_name']} | "
                f"Account : {b['account_number']} | "
                f"IFSC : {b['ifsc']}"
            )

        while True:
            acc1 = input("\nEnter Beneficiary Account Number (0 to go back) : ")
            if acc1 == "0":
                return None
            acc2 = input("Re-enter Beneficiary Account Number : ")
            if acc1 != acc2:
                print("Account Numbers Do Not Match")
                continue
            match = next((b for b in beneficiaries if str(b["account_number"]) == acc1), None)
            if match:
                dest_ifsc = match["ifsc"]
                break
            print("Beneficiary Not Found")

        src_balance = next(a["balance"] for a in accounts if a["id"] == src_id)
        while True:
            try:
                amount = Decimal(input("Enter Amount (0 to go back) : "))
                if amount == 0:
                    return None
                if amount <= 0:
                    print("Amount must be greater than zero")
                    continue
                if amount > src_balance:
                    print(f"Insufficient Balance. Available: ₹{src_balance}")
                    continue
                break
            except Exception:
                print("Enter Valid Amount")

        remarks = input("Enter Remarks : ")
        return src_id, int(acc1), dest_ifsc, amount, remarks

    @staticmethod
    def show_transfer_success(amount: Decimal, balance: Decimal) -> None:
        print("\nTransfer Successful")
        print(f"Transferred Amount : ₹{amount}")
        print(f"Updated Balance    : ₹{balance}")

    # --- Admin / Employee ---

    @staticmethod
    def show_pending_unassigned(accounts: list[dict]) -> None:
        if not accounts:
            print("No Pending Account Requests")
            return
        print("\n===== PENDING ACCOUNT REQUESTS =====")
        for a in accounts:
            print(
                f"Account ID : {a['id']} | "
                f"Customer ID : {a['customers_id']} | "
                f"Type : {a['account_type']}"
            )

    @staticmethod
    def get_allocation_input(managers: list[dict]) -> tuple[int, int]:
        account_id = int(input("\nEnter Account ID To Allocate : "))
        print("\n===== AVAILABLE MANAGERS =====")
        for m in managers:
            print(
                f"Employee ID : {m['id']} | "
                f"Name : {m['name']} | "
                f"Designation : {m['designation']}"
            )
        manager_id = int(input("\nEnter Manager Employee ID : "))
        return account_id, manager_id

    @staticmethod
    def show_assigned_pending(accounts: list[dict]) -> None:
        if not accounts:
            print("\nNo Accounts Assigned")
            return
        print("\n===== ASSIGNED ACCOUNTS =====")
        for a in accounts:
            print(
                f"Account ID : {a['id']} | "
                f"Customer : {a['name']} | "
                f"Type : {a['account_type']}"
            )

    @staticmethod
    def show_account_full_details(account: dict) -> None:
        print("\n===== CUSTOMER DETAILS =====")
        print(f"Account ID      : {account['account_id']}")
        print(f"Customer ID     : {account['customer_id']}")
        print(f"Name            : {account['name']}")
        print(f"DOB             : {account['date_of_birth']}")
        print(f"Gender          : {account['gender']}")
        print(f"Mobile          : {account['mobile_no']}")
        print(f"Email           : {account['mail_id']}")
        print(f"Occupation      : {account['occupation']}")
        print(f"Annual Income   : {account['annual_income']}")
        print(f"PAN Number      : {account['pan_no']}")
        print(f"Address         : {account['address']}")
        print(f"Account Type    : {account['account_type']}")

    @staticmethod
    def get_approve_reject_choice(account_id: int) -> str:
        aid = int(input("\nEnter Account ID : "))
        print("\n1. Approve")
        print("2. Reject")
        return input("Enter Choice : "), aid
