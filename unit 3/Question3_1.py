# Name: Rishabh Raj
# Enrollment Number: 11172
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04
    def __init__(self, account_number, owner, opening_balance=0):
        if not self.validate_account_number(account_number): raise ValueError("Account number must contain 6-12 digits.")
        if opening_balance < 0: raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number
        self.owner = owner
        self.__balance = float(opening_balance)
        self.history = [f"Account opened with {self.__balance:.2f}"]
        BankAccount.total_accounts += 1
    @staticmethod
    def validate_account_number(number): return str(number).isdigit() and 6 <= len(str(number)) <= 12
    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0: raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate
    def deposit(self, amount):
        if amount <= 0: raise ValueError("Deposit must be positive.")
        self.__balance += amount; self.history.append(f"Deposited {amount:.2f}")
    def withdraw(self, amount):
        if amount <= 0: raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance: raise ValueError("Insufficient funds; overdraft is not allowed.")
        self.__balance -= amount; self.history.append(f"Withdrew {amount:.2f}")
    def transfer(self, other, amount):
        self.withdraw(amount); other.deposit(amount); self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
    def apply_interest(self):
        interest = self.__balance * self.interest_rate; self.__balance += interest; self.history.append(f"Interest {interest:.2f}")
    def get_balance(self): return self.__balance
    def display(self): print(f"{self.owner} | A/C {self._account_number} | Balance: {self.__balance:.2f}")
def main():
    accounts = {}
    while True:
        print("\n1 Create 2 Deposit 3 Withdraw 4 Transfer 5 Show accounts 6 Update interest 7 Apply interest 0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0": break
            elif choice == "1":
                number = input("6-12 digit account number: "); owner = input("Owner name: "); balance = float(input("Opening balance: ")); accounts[number] = BankAccount(number, owner, balance); print("Account created.")
            elif choice in "234":
                number = input("Account number: "); account = accounts[number]; amount = float(input("Amount: "))
                if choice == "2": account.deposit(amount)
                elif choice == "3": account.withdraw(amount)
                else: account.transfer(accounts[input("Recipient account number: ")], amount)
                print("Transaction successful.")
            elif choice == "5":
                for account in accounts.values(): account.display()
                print("Total accounts:", BankAccount.total_accounts)
            elif choice == "6": BankAccount.update_interest_rate(float(input("New rate (e.g. 0.05): ")))
            elif choice == "7":
                for account in accounts.values(): account.apply_interest()
            else: print("Invalid choice.")
        except (ValueError, KeyError) as error: print("Unable to complete:", error)
    for account in accounts.values(): print(account.owner, "history:", account.history)
if __name__ == "__main__": main()
