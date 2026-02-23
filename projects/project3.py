class Bankaccount:
    bankname="equitybank"
    total_accounts=0
    interest_rates=0.02
    def __init__(self, account_number, account_holder, balance=0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        Bankaccount.total_accounts += 1

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: {amount}. New balance: {self.balance}")
        else:
            print("Insufficient funds or invalid withdrawal amount.")

    def get_balance(self):
        return self.balance

    def __str__(self):
        return f"Account Number: {self.account_number}, Account Holder: {self.account_holder}, Balance: {self.balance}"
    @classmethod
    def create_premium_account(cls, account_number, account_holder):
        premium_balance = 10000  # Default balance for premium accounts
        return cls(account_number, account_holder, premium_balance)
    #class method to modify interest rates
    @classmethod
    def set_interest_rate(cls, new_rate):
        cls.interest_rates = new_rate
        return f"Interest rate updated to {new_rate*100}%"
    #class method to get bank statistics
    @classmethod
    def get_bank_summary(cls):
        
        return {
            "Bank Name": cls.bankname,
            "Total Accounts": cls.total_accounts,
            "Interest Rate": f"{cls.interest_rates*100}%"
        }
if __name__ == "__main__":
    print("BANK ACCOUNT MANAGEMENT SYSTEM")

    acc1=Bankaccount("001","WILFRED KARIUKI",5000)
    acc2=Bankaccount.create_premium_account("002","Bob")
    print(acc1)
    print(acc2)
    acc1.deposit(1500)
    acc2.withdraw(2000)
    print(f"Balance for {acc1.account_holder}: {acc1.get_balance()}")
    print(f"Balance for {acc2.account_holder}: {acc2.get_balance()}")
    print(Bankaccount.set_interest_rate(0.03))
    print(Bankaccount.get_bank_summary())
