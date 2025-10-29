# Global variable to track total transactions
total_transactions = 0


class BankAccount:
    # Constructor
    def __init__(self, name, balance=0.0):
        self.name = name
        self.balance = balance
        print(f"Account created for {self.name} with balance ₹{self.balance}")

    # Deposit method
    def deposit(self, amount):
        global total_transactions
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        total_transactions += 1
        print(f"₹{amount} deposited successfully. New balance: ₹{self.balance}")

    # Withdraw method with inner function and lambda for fee
    def withdraw(self, amount):
        global total_transactions

        # Inner function to check withdrawal
        def can_withdraw(amt):
            return self.balance >= amt

        # Lambda function for 2% transaction fee
        transaction_fee = lambda amt: amt * 0.02

        if amount <= 0:
            print("Invalid withdrawal amount.")
            return

        total_deduction = amount + transaction_fee(amount)

        if can_withdraw(total_deduction):
            self.balance -= total_deduction
            total_transactions += 1
            print(f"₹{amount} withdrawn successfully (₹{transaction_fee(amount)} fee applied).")
            print(f"New balance: ₹{self.balance}")
        else:
            print("Insufficient funds for this withdrawal.")

    # Get balance
    def get_balance(self):
        print(f"Current balance for {self.name}: ₹{self.balance}")
        return self.balance


# --- First-Class Function Example ---
def apply_interest(account, interest_function):
    """Applies an interest function to the account balance."""
    new_balance = interest_function(account.balance)
    account.balance = new_balance
    print(f"Interest applied. Updated balance: ₹{account.balance}")


# --- Program Demonstration ---
if __name__ == "__main__":
    # Create account
    acc1 = BankAccount("Riya", 10000)

    # Perform transactions
    acc1.deposit(2000)
    acc1.withdraw(3000)
    acc1.get_balance()

    # Apply interest using a first-class function
    interest_rate = lambda bal: bal * 1.05  # 5% interest
    apply_interest(acc1, interest_rate)

    # Show global variable usage
    print(f"\nTotal transactions completed: {total_transactions}")
