#   Bank Account Management System (OOP)

class BankAccount:
    total_accounts = 0  # Class variable

    def __init__(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.balance = float(balance)
        self.transactions = []
        BankAccount.total_accounts += 1


    def deposit(self, amount):
        if amount <= 0:
            print("  [!] Deposit amount must be positive.")
            return
        self.balance += amount
        self.transactions.append(f"Deposited : Rs. {amount:,.2f}")
        print(f"  [+] Rs. {amount:,.2f} deposited. New Balance: Rs. {self.balance:,.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            print("  [!] Withdrawal amount must be positive.")
        elif amount > self.balance:
            print(f"  [!] Insufficient balance. Available: Rs. {self.balance:,.2f}")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn  : Rs. {amount:,.2f}")
            print(f"  [-] Rs. {amount:,.2f} withdrawn. Remaining: Rs. {self.balance:,.2f}")

    def check_balance(self):
        print(f"\n  Current Balance: Rs. {self.balance:,.2f}")

    def display(self):
        print("\n  ┌─────────────────────────────┐")
        print("  │      ACCOUNT DETAILS        │")
        print("  ├─────────────────────────────┤")
        print(f"  │  Owner   : {self.owner:<18} │")
        print(f"  │  Acc No  : {self.account_number:<18} │")
        print(f"  │  Balance : Rs. {self.balance:<14,.2f} │")
        print("  └─────────────────────────────┘")

    def show_transactions(self):
        if not self.transactions:
            print("\n  [!] No transactions yet.")
            return
        print("\n  ── Transaction History ──")
        for i, t in enumerate(self.transactions, 1):
            print(f"  {i}. {t}")

    # ── Class Method ──────────────────────────

    @classmethod
    def get_total_accounts(cls):
        print(f"\n  Total Accounts Created: {cls.total_accounts}")


# Subclasses (Inheritance)

class SavingsAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0, interest_rate=0.05):
        super().__init__(owner, account_number, balance)
        self.interest_rate = interest_rate  # 5% default
        self.account_type = "Savings"

    def apply_interest(self):
        interest = round(self.balance * self.interest_rate, 2)
        self.balance += interest
        self.transactions.append(f"Interest   : Rs. {interest:,.2f} ({self.interest_rate*100:.0f}%)")
        print(f"  [*] Interest applied: Rs. {interest:,.2f}. New Balance: Rs. {self.balance:,.2f}")

    def display(self):
        super().display()
        print(f"  Type: Savings | Interest Rate: {self.interest_rate*100:.0f}%")


class CurrentAccount(BankAccount):
    def __init__(self, owner, account_number, balance=0, overdraft_limit=5000):
        super().__init__(owner, account_number, balance)
        self.overdraft_limit = overdraft_limit
        self.account_type = "Current"

    def withdraw(self, amount):
        if amount <= 0:
            print("  [!] Amount must be positive.")
        elif amount > self.balance + self.overdraft_limit:
            print(f"  [!] Exceeds overdraft limit. Max you can withdraw: Rs. {self.balance + self.overdraft_limit:,.2f}")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn  : Rs. {amount:,.2f}")
            print(f"  [-] Rs. {amount:,.2f} withdrawn. Balance: Rs. {self.balance:,.2f}")

    def display(self):
        super().display()
        print(f"  Type: Current | Overdraft Limit: Rs. {self.overdraft_limit:,.2f}")


# Bank Class (manages all accounts)

class Bank:
    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}

    def add_account(self, account):
        self.accounts[account.account_number] = account
        print(f"\n  [✓] Account created for '{account.owner}' | No: {account.account_number}")

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def list_accounts(self):
        if not self.accounts:
            print("\n  No accounts found.")
            return
        print(f"\n  ── All Accounts in {self.bank_name} ──")
        print(f"  {'No.':<6} {'Owner':<20} {'Acc Number':<15} {'Balance':>12}")
        print(f"  {'─'*55}")
        for i, acc in enumerate(self.accounts.values(), 1):
            print(f"  {i:<6} {acc.owner:<20} {acc.account_number:<15} Rs. {acc.balance:>8,.2f}")


# 
# Main Menu

def main():
    bank = Bank("PyBank")

    while True:
        print("\n" + "="*40)
        print(f"    {bank.bank_name} — Main Menu")
        print("="*40)
        print("  1. Create Savings Account")
        print("  2. Create Current Account")
        print("  3. Deposit Money")
        print("  4. Withdraw Money")
        print("  5. Check Balance")
        print("  6. View Account Details")
        print("  7. Apply Interest (Savings only)")
        print("  8. Transaction History")
        print("  9. List All Accounts")
        print("  0. Exit")
        print("="*40)

        choice = input("  Enter choice: ").strip()

        if choice == "1":
            name   = input("  Owner Name   : ").strip()
            acc_no = input("  Account No   : ").strip()
            bal    = float(input("  Initial Balance: Rs. "))
            bank.add_account(SavingsAccount(name, acc_no, bal))

        elif choice == "2":
            name   = input("  Owner Name   : ").strip()
            acc_no = input("  Account No   : ").strip()
            bal    = float(input("  Initial Balance: Rs. "))
            bank.add_account(CurrentAccount(name, acc_no, bal))

        elif choice in ("3", "4", "5", "6", "7", "8"):
            acc_no = input("  Enter Account No: ").strip()
            acc = bank.get_account(acc_no)
            if not acc:
                print("  [!] Account not found.")
                continue

            if choice == "3":
                amt = float(input("  Deposit Amount: Rs. "))
                acc.deposit(amt)

            elif choice == "4":
                amt = float(input("  Withdraw Amount: Rs. "))
                acc.withdraw(amt)

            elif choice == "5":
                acc.check_balance()

            elif choice == "6":
                acc.display()

            elif choice == "7":
                if isinstance(acc, SavingsAccount):
                    acc.apply_interest()
                else:
                    print("  [!] Interest only applies to Savings accounts.")

            elif choice == "8":
                acc.show_transactions()

        elif choice == "9":
            bank.list_accounts()

        elif choice == "0":
            print("\n  Thank you for using PyBank. Goodbye!\n")
            break

        else:
            print("  [!] Invalid choice. Try again.")


if __name__ == "__main__":
    main()