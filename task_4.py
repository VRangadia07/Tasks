# Design and implement a Banking System using Object-Oriented Programming (OOP) in Python.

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
            raise InsufficientBalanceError("Withdrawal would violate minimum balance")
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
        
    def create_account(self, account):
        if account.account_number in self._accounts:
            raise DuplicateAccountError("Duplicate account number")
        self._accounts[account.account_number] = account
        
    def close_account(self, account_number):
        if account_number not in self._accounts:
            raise InvalidAccountError("Account does not exist")
        
        del self._accounts[account_number]
        
    def find_account(self, account_number):
        if account_number not in self._accounts:
            raise InvalidAccountError("Account not found")
        return self._accounts[account_number]
    
    def transfer(self, from_acc_no, to_acc_no, amount):
        if amount <= 0:
            raise ValueError("Transfer amount must be positive")
        
        from_account = self.find_account(from_acc_no)
        to_account = self.find_account(to_acc_no)
        
        # atomic transfer
        from_account.withdraw(amount)
        to_account.deposit(amount)
        
    
    def get_all_accounts(self):
        return list(self._accounts.values())
    
# Menu CLI
def main():
    bank = Bank()

    #created accounts
    bank.create_account(SavingsAccount(101, "Raj", 5000, 1000, 0.05))
    bank.create_account(CurrentAccount(102, "Jay", 2000, 1000))

    while True:
        print("\nBanking System")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transfer")
        print("4. Check Balance")
        print("5. Calculate Interest")
        print("6. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1": 
                acc_no = int(input("Account Number: "))
                try:
                    account = bank.find_account(acc_no)
                except InvalidAccountError:
                    print("Invalid account number")
                    continue
                
                amount = float(input("Deposit Amount: "))
                account = bank.find_account(acc_no)
                account.deposit(amount)
                print("Deposit successful")
                print(f"Current Balance:{account.get_balance()}")

            elif choice == "2":  
                acc_no = int(input("Account Number: "))
                try:
                    account = bank.find_account(acc_no)
                except InvalidAccountError:
                    print("Invalid account number")
                    continue
                
                amount = float(input("Withdraw Amount: "))
                account = bank.find_account(acc_no)
                account.withdraw(amount)
                print("Withdrawal successful")
                print(f"Remaining Balance:{account.get_balance()}")

            elif choice == "3": 
                from_acc = int(input("From Account: "))
                to_acc = int(input("To Account: "))
                try:
                    bank.find_account(from_acc)
                    bank.find_account(to_acc)
                except InvalidAccountError:
                    print("One or both account numbers are invalid")
                    continue
                
                amount = float(input("Amount: "))
                bank.transfer(from_acc, to_acc, amount)
                print("Transfer successful")
                print(f"From Account Balance:{bank.find_account(from_acc).get_balance()}")
                print(f"To Account Balance:{bank.find_account(to_acc).get_balance()}")

            elif choice == "4": 
                acc_no = int(input("Account Number: "))
                try:
                    account = bank.find_account(acc_no)
                except InvalidAccountError:
                    print("Invalid account number")
                    continue
                
                account = bank.find_account(acc_no)
                print(f"Balance:{account.get_balance()}")

            elif choice == "5":  
                acc_no = int(input("Account Number: "))
                try:
                    account = bank.find_account(acc_no)
                except InvalidAccountError:
                    print("Invalid account number")
                    continue
                
                account = bank.find_account(acc_no)
                if isinstance(account, SavingsAccount):
                    print(f"Interest:{account.calculate_interest()}")
                else:
                    print("Interest only available for Savings Account")

            elif choice == "6":
                print("Thank you for using the Banking System")
                break

            else:
                print("Invalid choice")

        except BankingError as e:
            print("Banking Error:", e)
        except ValueError as e:
            print("Input Error:", e)



if __name__ == "__main__":
    main()


# main
# if __name__ == "__main__":
    
#     try:
#         bank = Bank() 

#         # create accounts
#         saving1 = SavingsAccount(account_number=101, holder_name="raj", balance=5000, minimum_balance=1000, interest_rate=0.05)
#         current1 = CurrentAccount(account_number=102, holder_name="jay", balance=2000, overdraft_limit=1000)

#         bank.create_account(saving1)
#         bank.create_account(current1)
       
        
#         accounts = bank.get_all_accounts()

#         for acc in accounts:
#             print(acc.account_number, acc.get_balance())

#         # Deposit
#         try:
#             saving1.deposit(1000)  # raj balance = 6000
#         except ValueError as e:
#             print("Deposit failed:", e)


#         # Withdraw
#         try:
#             current1.withdraw(500)  # jay balance = 1500
#         except OverdraftLimitExceededError as e:
#             print("Withdraw failed:", e)

#         # Transfer
#         try:
#             bank.transfer(101, 102, 2000)  # raj 4000, jay 3500
#         except BankingError as e:
#             print("Transfer Failed:", e)
            
      

#         # Check balances
#         print(f"Raj Savings Account Balance: {saving1.get_balance()}")
#         print(f"Jay Current Account Balance: {current1.get_balance()}")

#         # Calculate interest for savings account
#         print(f"Raj Interest: {saving1.calculate_interest()}")
    
#     except BankingError as e:
#         print("Banking Error:", e)
        
#     except ValueError as e:
#         print("Input Error:", e)
        
# Take input from the command line for:
# - Account number
# - Withdrawal amount

# and after withdraal print the wihdraw ammount and the remaining amount

        # while True:
        #     print("1. withdraal")

        #     chosee = input("enter the chosee:")
    
        #     if chosee == "1":
        #         acc_no = int(input("enter account number:"))
        #         amount = int(input("enter the amount"))
        #         bank.find_account(acc_no).withdraw(amount)
        #         print(f"withdraal amount: {amount}")
        #         print(f"remanining amount: {saving1.get_balance()}")
        
        
        
# elif choice == "1":
#     acc_no = int(input("Account Number: "))
#     name = input("Holder Name: ")
#     balance = float(input("Initial Balance: "))

#     acc_type = input("Type (S = Savings / C = Current): ").upper()

#     if acc_type == "S":
#         bank.create_account(SavingsAccount(acc_no, name, balance))
#         print("Savings account created")

#     elif acc_type == "C":
#         bank.create_account(CurrentAccount(acc_no, name, balance))
#         print("Current account created")

#     else:
#         print("Invalid account type")
