"""
Implementation of get_transaction_history() for Issue #33
This file demonstrates the get_transaction_history() implementation
"""

import datetime
from typing import List, Optional


class Transaction:
    """Represents a transaction with an ID, type, amount, and timestamp."""
    
    def __init__(self, transaction_id: str, account_number: str, amount: float,
                 transaction_type: str, timestamp: datetime.datetime):
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.amount = amount
        self.transaction_type = transaction_type
        self.timestamp = timestamp
    
    def __repr__(self):
        return (f"Transaction(id={self.transaction_id}, type={self.transaction_type}, "
                f"amount={self.amount}, time={self.timestamp})")


class Account:
    """Represents a bank account with balance and transactions."""
    
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions: List[Transaction] = []
    
    def get_transaction_history(self) -> List[Transaction]:
        """
        Retrieves the transaction history of the account.
        
        Returns:
            List of Transaction objects representing all transactions
            
        Example:
            >>> account = Account("123456789012", "John Doe", 1000.0)
            >>> history = account.get_transaction_history()
            >>> for txn in history:
            ...     print(f"{txn.transaction_type}: ${txn.amount}")
        """
        return self.transactions


class Bank:
    """Bank class managing accounts."""
    
    def __init__(self, name: str):
        self.name = name
        self.accounts: List[Account] = []
    
    def get_account(self, account_number: str) -> Optional[Account]:
        """Retrieves an account by its number."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None
    
    def generate_account_statement(self, account_number: str) -> Optional[List[Transaction]]:
        """
        Generates a transaction history (statement) for a given account number.
        
        Args:
            account_number: Account number to generate statement for
            
        Returns:
            List of transactions if account found, None otherwise
            
        Example:
            >>> bank = Bank("Test Bank")
            >>> statement = bank.generate_account_statement("123456789012")
            >>> if statement:
            ...     print(f"Found {len(statement)} transactions")
            ...     for txn in statement:
            ...         print(f"  {txn.timestamp}: {txn.transaction_type} ${txn.amount}")
            ... else:
            ...     print("Account not found")
        """
        account = self.get_account(account_number)
        if account:
            return account.get_transaction_history()
        return None


# Test
if __name__ == "__main__":
    # Setup
    bank = Bank("Test Bank")
    account = Account("123456789012", "John Doe", 1000.0)
    
    # Add some transactions
    account.transactions.append(Transaction(
        "txn001", "123456789012", 500.0, "Deposit",
        datetime.datetime(2024, 1, 15, 10, 30)
    ))
    account.transactions.append(Transaction(
        "txn002", "123456789012", -200.0, "Withdrawal",
        datetime.datetime(2024, 1, 16, 14, 45)
    ))
    account.transactions.append(Transaction(
        "txn003", "123456789012", 1000.0, "Transfer In",
        datetime.datetime(2024, 1, 17, 9, 0)
    ))
    
    bank.accounts.append(account)
    
    # Test get_transaction_history from Account
    print("=== Account.get_transaction_history() ===")
    history = account.get_transaction_history()
    print(f"Total transactions: {len(history)}")
    for txn in history:
        print(f"  {txn.timestamp}: {txn.transaction_type} ${txn.amount}")
    
    # Test generate_account_statement from Bank
    print("\n=== Bank.generate_account_statement() ===")
    statement = bank.generate_account_statement("123456789012")
    if statement:
        print(f"Account statement with {len(statement)} transactions:")
        for txn in statement:
            print(f"  [{txn.transaction_id}] {txn.timestamp}: {txn.transaction_type} ${txn.amount}")
    
    # Test not found
    print("\n=== Test account not found ===")
    not_found = bank.generate_account_statement("999999999999")
    print(f"Result: {not_found}")
