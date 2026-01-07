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