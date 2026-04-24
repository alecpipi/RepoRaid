"""
Implementation of get_account() for Issue #20
This file demonstrates the get_account() implementation
"""

from typing import Optional, List


class Account:
    """Represents a bank account."""
    
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance


class Bank:
    """Bank class managing accounts."""
    
    def __init__(self, name: str):
        self.name = name
        self.accounts: List[Account] = []
    
    def get_account(self, account_number: str) -> Optional[Account]:
        """
        Retrieves an account by its number.
        
        Args:
            account_number: Unique account identifier
            
        Returns:
            Account object if found, None otherwise
            
        Example:
            >>> bank = Bank("Test Bank")
            >>> account = bank.get_account("123456789012")
            >>> if account:
            ...     print(f"Found: {account.account_holder}")
            ... else:
            ...     print("Account not found")
        """
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None


# Test
if __name__ == "__main__":
    bank = Bank("Test Bank")
    
    # Create test account
    test_account = Account("123456789012", "John Doe", 1000.0)
    bank.accounts.append(test_account)
    
    # Test get_account - found
    found = bank.get_account("123456789012")
    print(f"Found account: {found.account_holder if found else 'None'}")
    
    # Test get_account - not found
    not_found = bank.get_account("999999999999")
    print(f"Not found: {not_found}")
