"""
Implementation of generate_account_statement() for Issue #26
This file demonstrates the generate_account_statement() implementation
"""

import datetime
import uuid
from typing import List, Optional, Dict, Any


class Transaction:
    """Represents a transaction with an ID, type, amount, and timestamp."""
    
    def __init__(self, transaction_id: str, account_number: str, amount: float,
                 transaction_type: str, timestamp: datetime.datetime):
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.amount = amount
        self.transaction_type = transaction_type
        self.timestamp = timestamp
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert transaction to dictionary format."""
        return {
            "transaction_id": self.transaction_id,
            "account_number": self.account_number,
            "amount": self.amount,
            "transaction_type": self.transaction_type,
            "timestamp": self.timestamp.isoformat()
        }


class Account:
    """Represents a bank account with balance and transactions."""
    
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions: List[Transaction] = []
    
    def get_transaction_history(self) -> List[Transaction]:
        """Retrieves the transaction history."""
        return self.transactions


class Bank:
    """Bank class managing accounts and statements."""
    
    def __init__(self, name: str):
        self.name = name
        self.accounts: List[Account] = []
    
    def get_account(self, account_number: str) -> Optional[Account]:
        """Retrieves an account by its number."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None
    
    def generate_account_statement(self, account_number: str) -> Optional[Dict[str, Any]]:
        """
        Generates a comprehensive account statement for a given account number.
        
        Args:
            account_number: Account number to generate statement for
            
        Returns:
            Dictionary containing account details and transaction history,
            or None if account not found
            
        Example:
            >>> bank = Bank("Test Bank")
            >>> statement = bank.generate_account_statement("ACC001")
            >>> if statement:
            ...     print(f"Account: {statement['account_holder']}")
            ...     print(f"Balance: ${statement['current_balance']}")
            ...     print(f"Transactions: {len(statement['transactions'])}")
            ... else:
            ...     print("Account not found")
        """
        account = self.get_account(account_number)
        
        if not account:
            return None
        
        # Get transaction history
        transactions = account.get_transaction_history()
        
        # Calculate summary statistics
        total_deposits = sum(t.amount for t in transactions if t.amount > 0)
        total_withdrawals = sum(abs(t.amount) for t in transactions if t.amount < 0)
        
        # Build statement
        statement = {
            "bank_name": self.name,
            "account_number": account.account_number,
            "account_holder": account.account_holder,
            "current_balance": account.balance,
            "statement_date": datetime.datetime.now().isoformat(),
            "total_transactions": len(transactions),
            "total_deposits": total_deposits,
            "total_withdrawals": total_withdrawals,
            "transactions": [t.to_dict() for t in transactions]
        }
        
        return statement
    
    def print_account_statement(self, account_number: str) -> bool:
        """
        Prints a formatted account statement to console.
        
        Args:
            account_number: Account number to print statement for
            
        Returns:
            True if statement printed, False if account not found
        """
        statement = self.generate_account_statement(account_number)
        
        if not statement:
            print(f"Account {account_number} not found")
            return False
        
        # Print formatted statement
        print("=" * 60)
        print(f"{'ACCOUNT STATEMENT':^60}")
        print("=" * 60)
        print(f"Bank: {statement['bank_name']}")
        print(f"Account Number: {statement['account_number']}")
        print(f"Account Holder: {statement['account_holder']}")
        print(f"Statement Date: {statement['statement_date']}")
        print("-" * 60)
        print(f"Current Balance: ${statement['current_balance']:.2f}")
        print(f"Total Deposits: ${statement['total_deposits']:.2f}")
        print(f"Total Withdrawals: ${statement['total_withdrawals']:.2f}")
        print(f"Total Transactions: {statement['total_transactions']}")
        print("-" * 60)
        
        if statement['transactions']:
            print("Transaction History:")
            print(f"{'ID':<18} {'Type':<20} {'Amount':>12} {'Date'}")
            print("-" * 60)
            for txn in statement['transactions']:
                amount_str = f"${abs(txn['amount']):.2f}"
                print(f"{txn['transaction_id']:<18} {txn['transaction_type']:<20} "
                      f"{amount_str:>12} {txn['timestamp'][:10]}")
        else:
            print("No transactions found")
        
        print("=" * 60)
        return True


# Test
if __name__ == "__main__":
    # Setup
    bank = Bank("Test Bank")
    account = Account("ACC001", "Alice Johnson", 1500.0)
    
    # Add some transactions
    account.transactions.append(Transaction(
        "TXN001", "ACC001", 2000.0, "Initial Deposit",
        datetime.datetime(2024, 1, 1, 9, 0)
    ))
    account.transactions.append(Transaction(
        "TXN002", "ACC001", -300.0, "ATM Withdrawal",
        datetime.datetime(2024, 1, 5, 14, 30)
    ))
    account.transactions.append(Transaction(
        "TXN003", "ACC001", -200.0, "Grocery Store",
        datetime.datetime(2024, 1, 10, 18, 45)
    ))
    account.transactions.append(Transaction(
        "TXN004", "ACC001", 500.0, "Salary Deposit",
        datetime.datetime(2024, 1, 15, 9, 0)
    ))
    account.transactions.append(Transaction(
        "TXN005", "ACC001", -500.0, "Rent Payment",
        datetime.datetime(2024, 1, 20, 10, 0)
    ))
    
    bank.accounts.append(account)
    
    # Test generate_account_statement
    print("=== Test 1: Generate Statement (Dictionary) ===")
    statement = bank.generate_account_statement("ACC001")
    if statement:
        print(f"Account: {statement['account_holder']}")
        print(f"Balance: ${statement['current_balance']}")
        print(f"Transactions: {statement['total_transactions']}")
        print(f"Total Deposits: ${statement['total_deposits']}")
        print(f"Total Withdrawals: ${statement['total_withdrawals']}")
    
    # Test print_account_statement
    print("\n=== Test 2: Print Formatted Statement ===")
    bank.print_account_statement("ACC001")
    
    # Test account not found
    print("\n=== Test 3: Account Not Found ===")
    result = bank.generate_account_statement("INVALID")
    print(f"Result: {result}")
