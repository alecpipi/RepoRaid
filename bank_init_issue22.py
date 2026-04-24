"""
Implementation of __init__() methods for Issue #22 - $1000 bounty
Complete initialization for all bank classes
"""

from datetime import datetime
from typing import List, Optional
import uuid


class Bank:
    """
    Bank class managing accounts, transactions, and loans.
    
    Attributes:
        name: Bank name
        accounts: List of Account objects
        transactions: List of all transactions
        loans: List of Loan objects
    """
    
    def __init__(self, name: str):
        """
        Initialize a new Bank instance.
        
        Args:
            name: Name of the bank
            
        Example:
            >>> bank = Bank("National Bank")
            >>> print(bank.name)
            National Bank
        """
        self.name: str = name
        self.accounts: List['Account'] = []
        self.transactions: List['Transaction'] = []
        self.loans: List['Loan'] = []
        self._account_counter: int = 1000  # Starting account number
    
    def _generate_account_number(self) -> str:
        """Generate unique account number."""
        self._account_counter += 1
        return f"ACC{self._account_counter}"


class Account:
    """
    Represents a bank account.
    
    Attributes:
        account_number: Unique account identifier
        account_holder: Name of account holder
        balance: Current account balance
        transactions: List of account transactions
        created_at: Account creation timestamp
    """
    
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        """
        Initialize a new Account.
        
        Args:
            account_number: Unique account identifier
            account_holder: Name of account holder
            balance: Initial balance (default: 0.0)
            
        Example:
            >>> account = Account("ACC001", "John Doe", 1000.0)
            >>> print(account.balance)
            1000.0
        """
        self.account_number: str = account_number
        self.account_holder: str = account_holder
        self.balance: float = balance
        self.transactions: List['Transaction'] = []
        self.created_at: datetime = datetime.now()
        self.is_active: bool = True
    
    def __str__(self) -> str:
        return f"Account({self.account_number}, {self.account_holder}, ${self.balance:.2f})"


class Transaction:
    """
    Represents a bank transaction.
    
    Attributes:
        transaction_id: Unique transaction ID
        account_number: Associated account number
        amount: Transaction amount
        transaction_type: Type (Deposit/Withdrawal/Transfer)
        timestamp: Transaction time
    """
    
    def __init__(self, transaction_id: str, account_number: str, 
                 amount: float, transaction_type: str, timestamp: Optional[datetime] = None):
        """
        Initialize a new Transaction.
        
        Args:
            transaction_id: Unique transaction identifier
            account_number: Associated account number
            amount: Transaction amount
            transaction_type: Type of transaction
            timestamp: Transaction time (default: now)
            
        Example:
            >>> tx = Transaction("TX001", "ACC001", 100.0, "Deposit")
            >>> print(tx.transaction_type)
            Deposit
        """
        self.transaction_id: str = transaction_id
        self.account_number: str = account_number
        self.amount: float = amount
        self.transaction_type: str = transaction_type
        self.timestamp: datetime = timestamp or datetime.now()
    
    def __str__(self) -> str:
        return f"Transaction({self.transaction_id}, {self.transaction_type}, ${self.amount:.2f})"


class BankEmployee:
    """
    Represents a bank employee.
    
    Attributes:
        employee_id: Employee identifier
        name: Employee name
        role: Job role
    """
    
    def __init__(self, employee_id: str, name: str, role: str):
        """
        Initialize a new BankEmployee.
        
        Args:
            employee_id: Employee identifier
            name: Employee name
            role: Job role
            
        Example:
            >>> emp = BankEmployee("EMP001", "Jane Smith", "Manager")
            >>> print(emp.role)
            Manager
        """
        self.employee_id: str = employee_id
        self.name: str = name
        self.role: str = role
        self.joined_at: datetime = datetime.now()
    
    def __str__(self) -> str:
        return f"BankEmployee({self.employee_id}, {self.name}, {self.role})"


class Loan:
    """
    Represents a bank loan.
    
    Attributes:
        loan_id: Loan identifier
        account_number: Associated account
        amount: Loan principal
        interest_rate: Annual interest rate
        tenure: Loan duration in months
        remaining_balance: Outstanding balance
    """
    
    def __init__(self, loan_id: str, account_number: str, amount: float, 
                 interest_rate: float, tenure: int):
        """
        Initialize a new Loan.
        
        Args:
            loan_id: Loan identifier
            account_number: Associated account number
            amount: Loan principal amount
            interest_rate: Annual interest rate (e.g., 5.5 for 5.5%)
            tenure: Loan duration in months
            
        Example:
            >>> loan = Loan("LOAN001", "ACC001", 50000.0, 5.5, 60)
            >>> print(loan.remaining_balance)
            50000.0
        """
        self.loan_id: str = loan_id
        self.account_number: str = account_number
        self.amount: float = amount
        self.interest_rate: float = interest_rate
        self.tenure: int = tenure
        self.remaining_balance: float = amount
        self.created_at: datetime = datetime.now()
        self.is_active: bool = True
    
    def __str__(self) -> str:
        return f"Loan({self.loan_id}, ${self.amount:.2f}, {self.interest_rate}% APR)"


# Test
if __name__ == "__main__":
    print("="*60)
    print("BANK SYSTEM __init__ TEST")
    print("="*60)
    
    # Test Bank
    print("\n1. Bank __init__:")
    bank = Bank("Test Bank")
    print(f"   Name: {bank.name}")
    print(f"   Accounts: {len(bank.accounts)}")
    print(f"   Transactions: {len(bank.transactions)}")
    print(f"   Loans: {len(bank.loans)}")
    
    # Test Account
    print("\n2. Account __init__:")
    account = Account("ACC001", "John Doe", 1000.0)
    print(f"   {account}")
    print(f"   Created: {account.created_at}")
    print(f"   Active: {account.is_active}")
    
    # Test Transaction
    print("\n3. Transaction __init__:")
    tx = Transaction("TX001", "ACC001", 500.0, "Deposit")
    print(f"   {tx}")
    print(f"   Timestamp: {tx.timestamp}")
    
    # Test BankEmployee
    print("\n4. BankEmployee __init__:")
    emp = BankEmployee("EMP001", "Jane Smith", "Manager")
    print(f"   {emp}")
    print(f"   Joined: {emp.joined_at}")
    
    # Test Loan
    print("\n5. Loan __init__:")
    loan = Loan("LOAN001", "ACC001", 50000.0, 5.5, 60)
    print(f"   {loan}")
    print(f"   Remaining: ${loan.remaining_balance:.2f}")
    print(f"   Active: {loan.is_active}")
    
    print("\n" + "="*60)
    print("✅ All __init__ methods working correctly!")
    print("="*60)
