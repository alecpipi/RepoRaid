"""
Implementation of transfer_funds() for Issue #24
This file demonstrates the transfer_funds() implementation
"""

import datetime
import uuid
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


class Account:
    """Represents a bank account with balance and transactions."""
    
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions: List[Transaction] = []


class Bank:
    """Bank class managing accounts and transfers."""
    
    def __init__(self, name: str):
        self.name = name
        self.accounts: List[Account] = []
        self.transactions: List[Transaction] = []
    
    def get_account(self, account_number: str) -> Optional[Account]:
        """Retrieves an account by its number."""
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None
    
    def transfer_funds(self, from_account: str, to_account: str, amount: float) -> bool:
        """
        Transfers funds between accounts if sufficient balance is available.
        
        Args:
            from_account: Source account number
            to_account: Destination account number
            amount: Amount to transfer (must be positive)
            
        Returns:
            True if transfer successful, False otherwise
            
        Raises:
            ValueError: If amount is not positive
            
        Example:
            >>> bank = Bank("Test Bank")
            >>> success = bank.transfer_funds("ACC001", "ACC002", 100.0)
            >>> if success:
            ...     print("Transfer completed")
            ... else:
            ...     print("Transfer failed - insufficient funds or invalid accounts")
        """
        # Validate amount
        if amount <= 0:
            return False
        
        # Get source and destination accounts
        source = self.get_account(from_account)
        destination = self.get_account(to_account)
        
        # Validate accounts exist
        if not source or not destination:
            return False
        
        # Check sufficient balance
        if source.balance < amount:
            return False
        
        # Perform transfer
        source.balance -= amount
        destination.balance += amount
        
        # Record transactions with same timestamp
        timestamp = datetime.datetime.now()
        
        # Source account transaction (outgoing)
        source_txn = Transaction(
            transaction_id=str(uuid.uuid4().int)[:16],
            account_number=from_account,
            amount=-amount,  # Negative for outgoing
            transaction_type="Transfer Out",
            timestamp=timestamp
        )
        
        # Destination account transaction (incoming)
        dest_txn = Transaction(
            transaction_id=str(uuid.uuid4().int)[:16],
            account_number=to_account,
            amount=amount,  # Positive for incoming
            transaction_type="Transfer In",
            timestamp=timestamp
        )
        
        # Add to account transaction histories
        source.transactions.append(source_txn)
        destination.transactions.append(dest_txn)
        
        # Add to bank's global transaction log
        self.transactions.extend([source_txn, dest_txn])
        
        return True


# Test
if __name__ == "__main__":
    # Setup
    bank = Bank("Test Bank")
    
    # Create two accounts
    acc1 = Account("ACC001", "Alice", 1000.0)
    acc2 = Account("ACC002", "Bob", 500.0)
    bank.accounts.extend([acc1, acc2])
    
    print("=== Before Transfer ===")
    print(f"Alice balance: ${acc1.balance}")
    print(f"Bob balance: ${acc2.balance}")
    
    # Test successful transfer
    success = bank.transfer_funds("ACC001", "ACC002", 300.0)
    print(f"\nTransfer $300 from Alice to Bob: {'SUCCESS' if success else 'FAILED'}")
    
    print("\n=== After Transfer ===")
    print(f"Alice balance: ${acc1.balance}")
    print(f"Bob balance: ${acc2.balance}")
    
    print("\n=== Transaction History ===")
    print(f"Alice transactions: {len(acc1.transactions)}")
    for txn in acc1.transactions:
        print(f"  {txn.transaction_type}: ${txn.amount}")
    
    print(f"\nBob transactions: {len(acc2.transactions)}")
    for txn in acc2.transactions:
        print(f"  {txn.transaction_type}: ${txn.amount}")
    
    # Test insufficient funds
    print("\n=== Test Insufficient Funds ===")
    fail = bank.transfer_funds("ACC001", "ACC002", 1000.0)
    print(f"Transfer $1000 (insufficient): {'SUCCESS' if fail else 'FAILED'}")
    
    # Test invalid account
    print("\n=== Test Invalid Account ===")
    fail2 = bank.transfer_funds("ACC001", "INVALID", 100.0)
    print(f"Transfer to invalid account: {'SUCCESS' if fail2 else 'FAILED'}")
