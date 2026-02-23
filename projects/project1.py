class Bankaccount:
    _total_accounts = 0
    _accounts=[]
    _interest_rate = 0.02  # 2% annual interest rate
    def __init__(self, account_holder, initial_balance=0):
        self.account_holder = account_holder
        self.balance = initial_balance
        self.account_id=f"ACC{Bankaccount._total_accounts + 1:04d}"
        self._total_accounts += 1
        Bankaccount._accounts.append(self)
    def __str__(self):
        return f"Account ID: {self.account_id}, Holder: {self.account_holder}, Balance: ${self.balance:.2f}"
    @classmethod
    def create_account(cls, account_holder, initial_deposit=0):
        return cls(account_holder, initial_deposit)
    @classmethod
    def get_total_accounts(cls):
        return cls._total_accounts
    @classmethod
    def get_average_balance(cls):
        if cls._total_accounts == 0:
            return 0
        total_balance = sum(account.balance for account in cls._accounts)
        return total_balance / cls._total_accounts
    @classmethod
    def apply_interest_to_all(cls):
        for account in cls._accounts:
            interest = account.balance * cls._interest_rate
            account.balance += interest
    @classmethod
    def set_interest_rate(cls, new_rate):
        cls._interest_rate = new_rate
        return f"Interest rate updated to {new_rate*100}%" 

    @classmethod
    def get_interest_rate(cls):
        return cls._interest_rate
    @classmethod
    def find_accounts_below_balance(cls, threshold):
        return [account for account in cls._accounts if account.balance < threshold]
    @classmethod
    def get_bank_summary(cls):
        summary = f"Total Accounts: {cls._total_accounts}\n"
        summary += f"Average Balance: ${cls.get_average_balance():.2f}\n"
        summary += f"Current Interest Rate: {cls._interest_rate*100}%\n"
        return summary
if __name__ == "__main__":
    acc1=Bankaccount.create_account("Alice", 1000)
    acc2=Bankaccount.create_account("Bob", 500)
    acc3=Bankaccount("Charlie", 2000)
    print(acc1)
    print(acc2)
    print(acc3)
    print(Bankaccount.get_total_accounts())
    print(f"Average Balance: ${Bankaccount.get_average_balance():.2f}")
    print(Bankaccount.set_interest_rate(0.03))
    Bankaccount.apply_interest_to_all()
    print(acc1)
    print(acc2)
    print(acc3)
    low_balance_accounts = Bankaccount.find_accounts_below_balance(800)
    for acc in low_balance_accounts:
        print(f"Low Balance Account: {acc}")
        