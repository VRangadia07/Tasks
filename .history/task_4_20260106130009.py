from abc import abstractmethod, ABC

# Custom Exceptions
class BankingError(Exception):
    pass

class InsufficientBalanceError(BankingError):
    pass

class InvalidAccountError(BankingError):
    pass

class OverdraftLimitExceededError(BankingError):
    pass

class DuplicateAccountError(BankingError):
    pass


# Account Base Class
class Account(ABC):
    def __init__(self, account_number, holder_name, balance=0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        
        self._account_number = account_number
        self._holder_name = holder_name
        self._balance = balance

    @property
    def account_number(self):
        return self._account_number

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    @abstractmethod
    def withdraw(self, amount):
        pass

    def get_balance(self):
        return self._balance
    
# Savings Account
class SavingsAccount(Account):
    def __init__(self, account_number, holder_name, balance=0.0, minimum_balance=1000.0, interest_rate=0.04):
        super().__init__(account_number, holder_name, balance)
        self._minimum_balance = minimum_balance
        self._interest_rate = interest_rate
        
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self._balance - amount < self._minimum_balance:
            raise InsufficientBalanceError(
                "Withdrawal would violate minimum balance"
            )
        self._balance -= amount
        
    def calculate_interest(self):
        return self._balance * self._interest_rate


# Current Account
class CurrentAccount(Account):
    def __init__(self, account_number, holder_name, balance=0.0, overdraft_limit=5000.0):
        super().__init__(account_number, holder_name, balance)
        self._overdraft_limit = overdraft_limit
        
    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self._balance - amount < self._overdraft_limit:
            raise OverdraftLimitExceededError("Overdraft limit exceeded")
        
        self._balance -= amount
        

# Bank class
class Bank:
    def __init__(self):
        self._accounts = {}
        
    def cerate_account(self, account):
        if account.account_number in self._accounts:
            raise DuplicateAccountError("Duplicate account number")
        self._accounts[account.account_number] = account