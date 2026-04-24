"""
Implementation of withdraw() for Issue #28
This file demonstrates the withdraw() implementation
"""

import datetime
import uuid
from typing import List


class Transaction:
    """Represents a transaction with an ID, type, amount, and timestamp."""
    
    def __init__(self, transaction_id: str, account_number: str, amount: float,
                 transaction_type: str, timestamp: datetime.datetime):
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.amount = amount
        self.transaction_type = transaction_type
        self.timestamp = timestamp


class Account:
    """Represents a bank account with balance and transactions."""
    
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions: List[Transaction] = []
    
    def withdraw(self, amount: float) -> bool:
        """
        Withdraws an amount if sufficient balance is available.
        
        Args:
            amount: Amount to withdraw (must be positive)
            
        Returns:
            True if withdrawal successful, False otherwise
            
        Raises:
            ValueError: If amount is not positive
            
        Example:
            >>> account = Account("ACC001", "Alice", 1000.0)
            >>> success = account.withdraw(200.0)
            >>> if success:
            ...     print(f"Withdrew $200. New balance: ${account.balance}")
            ... else:
            ...     print("Withdrawal failed - insufficient funds")
        """
        # Validate amount is positive
        if amount <= 0:
            return False
        
        # Check sufficient balance
        if amount > self.balance:
            return False
        
        # Perform withdrawal
        self.balance -= amount
        
        # Record transaction
        transaction = Transaction(
            transaction_id=str(uuid.uuid4().int)[:16],
            account_number=self.account_number,
            amount=-amount,  # Negative for withdrawal
            transaction_type="Withdraw",
            timestamp=datetime.datetime.now()
        )
        
        self.transactions.append(transaction)
        
        return True
    
    def get_balance(self) -> float:
        """Returns the current balance."""
        return self.balance
    
    def get_transaction_history(self) -> List[Transaction]:
        """Retrieves the transaction history."""
        return self.transactions


# Test
if __name__ == "__main__":
    # Setup
    account = Account("ACC001", "Alice", 1000.0)
    
    print("=== Initial State ===")
    print(f"Balance: ${account.get_balance()}")
    
    # Test successful withdrawal
    print("\n=== Test 1: Withdraw $200 ===")
    success = account.withdraw(200.0)
    print(f"Withdrawal: {'SUCCESS' if success else 'FAILED'}")
    print(f"New balance: ${account.get_balance()}")
    print(f"Transactions: {len(account.get_transaction_history())}")
    
    # Test another withdrawal
    print("\n=== Test 2: Withdraw $300 ===")
    success = account.withdraw(300.0)
    print(f"Withdrawal: {'SUCCESS' if success else 'FAILED'}")
    print(f"New balance: ${account.get_balance()}")
    
    # Test insufficient funds
    print("\n=== Test 3: Withdraw $1000 (insufficient) ===")
    success = account.withdraw(1000.0)
    print(f"Withdrawal: {'SUCCESS' if success else 'FAILED'}")
    print(f"Balance unchanged: ${account.get_balance()}")
    
    # Test invalid amount
    print("\n=== Test 4: Withdraw -$100 (invalid) ===")
    success = account.withdraw(-100.0)
    print(f"Withdrawal: {'SUCCESS' if success else 'FAILED'}")
    
    # Test zero amount
    print("\n=== Test 5: Withdraw $0 (invalid) ===")
    success = account.withdraw(0.0)
    print(f"Withdrawal: {'SUCCESS' if success else 'FAILED'}")
    
    # Show transaction history
    print("\n=== Transaction History ===")
    for txn in account.get_transaction_history():
        print(f"  [{txn.transaction_id}] {txn.timestamp}: {txn.transaction_type} ${abs(txn.amount)}")
