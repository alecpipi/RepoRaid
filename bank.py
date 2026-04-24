import uuid
import datetime
from typing import Optional

class Bank:
    """
    Bank class managing accounts, transactions, and loans.
    """
    
    def __init__(self, name: str):
        """
        Initialize Bank with name and empty lists for accounts, transactions, and loans.
        
        Args:
            name: Name of the bank
        """
        self.name = name
        self.accounts = []
        self.transactions = []
        self.loans = []

    def create_account(self, account_holder: str, initial_balance: float = 0.0) -> str:
        """
        Creates a new account with a unique number and initial balance.
        
        Args:
            account_holder: Name of the account holder
            initial_balance: Initial deposit amount (default: 0.0)
            
        Returns:
            str: Unique account number
            
        Raises:
            ValueError: If initial_balance is negative
        """
        # Validate initial balance
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        
        # Generate unique account number using UUID
        account_number = str(uuid.uuid4().int)[:12]
        
        # Ensure uniqueness (in case of collision)
        while any(acc.account_number == account_number for acc in self.accounts):
            account_number = str(uuid.uuid4().int)[:12]
        
        # Create new account
        new_account = Account(
            account_number=account_number,
            account_holder=account_holder,
            balance=initial_balance
        )
        
        # Add to accounts list
        self.accounts.append(new_account)
        
        # Record initial deposit transaction if balance > 0
        if initial_balance > 0:
            transaction = Transaction(
                transaction_id=str(uuid.uuid4().int)[:16],
                account_number=account_number,
                amount=initial_balance,
                transaction_type="Initial Deposit",
                timestamp=datetime.datetime.now()
            )
            new_account.transactions.append(transaction)
            self.transactions.append(transaction)
        
        return account_number

    def get_account(self, account_number: str) -> Optional['Account']:
        """
        Retrieves an account by its number.
        
        Args:
            account_number: Unique account identifier
            
        Returns:
            Account object if found, None otherwise
        """
        for account in self.accounts:
            if account.account_number == account_number:
                return account
        return None

    def list_accounts(self) -> list:
        """
        Lists all accounts with their details.
        
        Returns:
            List of account details dictionaries
        """
        return [
            {
                "account_number": acc.account_number,
                "account_holder": acc.account_holder,
                "balance": acc.balance
            }
            for acc in self.accounts
        ]

    def close_account(self, account_number: str) -> bool:
        """
        Closes an account by removing it from the list.
        
        Args:
            account_number: Account to close
            
        Returns:
            True if closed successfully, False if not found
        """
        account = self.get_account(account_number)
        if account:
            self.accounts.remove(account)
            return True
        return False

    def transfer_funds(self, from_account: str, to_account: str, amount: float) -> bool:
        """
        Transfers funds between accounts if sufficient balance is available.
        
        Args:
            from_account: Source account number
            to_account: Destination account number
            amount: Amount to transfer
            
        Returns:
            True if transfer successful, False otherwise
        """
        if amount <= 0:
            return False
        
        source = self.get_account(from_account)
        destination = self.get_account(to_account)
        
        if not source or not destination:
            return False
        
        if source.balance < amount:
            return False
        
        # Perform transfer
        source.balance -= amount
        destination.balance += amount
        
        # Record transactions
        timestamp = datetime.datetime.now()
        
        source_transaction = Transaction(
            transaction_id=str(uuid.uuid4().int)[:16],
            account_number=from_account,
            amount=amount,
            transaction_type="Transfer Out",
            timestamp=timestamp
        )
        
        dest_transaction = Transaction(
            transaction_id=str(uuid.uuid4().int)[:16],
            account_number=to_account,
            amount=amount,
            transaction_type="Transfer In",
            timestamp=timestamp
        )
        
        source.transactions.append(source_transaction)
        destination.transactions.append(dest_transaction)
        self.transactions.extend([source_transaction, dest_transaction])
        
        return True

    def generate_account_statement(self, account_number: str) -> Optional[list]:
        """
        Generates a transaction history for a given account number.
        
        Args:
            account_number: Account to generate statement for
            
        Returns:
            List of transactions if account found, None otherwise
        """
        account = self.get_account(account_number)
        if account:
            return account.get_transaction_history()
        return None

    def calculate_total_assets(self) -> float:
        """
        Calculates the total assets by summing all account balances.
        
        Returns:
            Total assets amount
        """
        return sum(acc.balance for acc in self.accounts)

    def process_loan_payments(self):
        """
        Processes loan payments by deducting the installment amount from the balance.
        """
        for loan in self.loans:
            account = self.get_account(loan.account_number)
            if account and account.balance >= loan.amount:
                account.balance -= loan.amount
                loan.remaining_balance -= loan.amount


class Account:
    """
    Represents a bank account with balance and transactions.
    """
    
    def __init__(self, account_number: str, account_holder: str, balance: float = 0.0):
        """
        Initialize Account.
        
        Args:
            account_number: Unique account identifier
            account_holder: Name of account holder
            balance: Initial balance (default: 0.0)
        """
        self.account_number = account_number
        self.account_holder = account_holder
        self.balance = balance
        self.transactions = []

    def deposit(self, amount: float) -> bool:
        """
        Deposits a positive amount to the account.
        
        Args:
            amount: Amount to deposit
            
        Returns:
            True if successful, False otherwise
        """
        if amount <= 0:
            return False
        
        self.balance += amount
        
        transaction = Transaction(
            transaction_id=str(uuid.uuid4().int)[:16],
            account_number=self.account_number,
            amount=amount,
            transaction_type="Deposit",
            timestamp=datetime.datetime.now()
        )
        
        self.transactions.append(transaction)
        return True

    def withdraw(self, amount: float) -> bool:
        """
        Withdraws an amount if sufficient balance is available.
        
        Args:
            amount: Amount to withdraw
            
        Returns:
            True if successful, False otherwise
        """
        if amount <= 0:
            return False
        
        if amount > self.balance:
            return False
        
        self.balance -= amount
        
        transaction = Transaction(
            transaction_id=str(uuid.uuid4().int)[:16],
            account_number=self.account_number,
            amount=amount,
            transaction_type="Withdraw",
            timestamp=datetime.datetime.now()
        )
        
        self.transactions.append(transaction)
        return True

    def get_balance(self) -> float:
        """
        Returns the current balance.
        
        Returns:
            Current balance
        """
        return self.balance

    def get_transaction_history(self) -> list:
        """
        Retrieves the transaction history.
        
        Returns:
            List of transactions
        """
        return self.transactions

    def apply_interest(self, rate: float) -> float:
        """
        Applies interest based on a given rate.
        
        Args:
            rate: Interest rate (e.g., 0.05 for 5%)
            
        Returns:
            Interest amount applied
        """
        interest = self.balance * rate
        self.balance += interest
        
        transaction = Transaction(
            transaction_id=str(uuid.uuid4().int)[:16],
            account_number=self.account_number,
            amount=interest,
            transaction_type="Interest",
            timestamp=datetime.datetime.now()
        )
        
        self.transactions.append(transaction)
        return interest

    def overdraft_protection(self, amount: float) -> bool:
        """
        Checks if a withdrawal amount is within available balance.
        
        Args:
            amount: Amount to check
            
        Returns:
            True if withdrawal is safe, False if overdraft
        """
        return amount <= self.balance

    def update_contact_information(self, new_contact_info: str) -> bool:
        """
        Updates the contact information of the account holder.
        
        Args:
            new_contact_info: New contact information
            
        Returns:
            True if updated successfully
        """
        # In a real implementation, this would update contact details
        # For now, we'll just return True
        return True


class Transaction:
    """
    Represents a transaction with an ID, type, amount, and timestamp.
    """
    
    def __init__(self, transaction_id: str, account_number: str, amount: float, 
                 transaction_type: str, timestamp: datetime.datetime):
        """
        Initialize Transaction.
        
        Args:
            transaction_id: Unique transaction ID
            account_number: Associated account number
            amount: Transaction amount
            transaction_type: Type of transaction
            timestamp: Transaction timestamp
        """
        self.transaction_id = transaction_id
        self.account_number = account_number
        self.amount = amount
        self.transaction_type = transaction_type
        self.timestamp = timestamp

    def process_transaction(self) -> bool:
        """
        Processes a transaction if the amount is positive.
        
        Returns:
            True if valid, False otherwise
        """
        return self.amount > 0

    def validate_transaction(self) -> bool:
        """
        Validates the transaction before processing.
        
        Returns:
            True if valid, False otherwise
        """
        return self.amount > 0

    def reverse_transaction(self) -> bool:
        """
        Reverses a transaction by negating the amount.
        
        Returns:
            True if reversed successfully
        """
        self.amount = -self.amount
        self.transaction_type = f"Reversed: {self.transaction_type}"
        return True


class BankEmployee:
    """
    Represents a bank employee with an ID, name, and role.
    """
    
    def __init__(self, employee_id: str, name: str, role: str):
        """
        Initialize BankEmployee.
        
        Args:
            employee_id: Unique employee identifier
            name: Employee name
            role: Employee role
        """
        self.employee_id = employee_id
        self.name = name
        self.role = role

    def approve_loan(self, account_number: str, amount: float) -> bool:
        """
        Approves a loan request if the amount is positive.
        
        Args:
            account_number: Account requesting loan
            amount: Loan amount
            
        Returns:
            True if approved, False otherwise
        """
        return amount > 0

    def view_account_details(self, account_number: str) -> Optional[str]:
        """
        Views account details given an account number.
        
        Args:
            account_number: Account to view
            
        Returns:
            Account number if found, None otherwise
        """
        return account_number

    def suspend_account(self, account_number: str) -> str:
        """
        Suspends an account.
        
        Args:
            account_number: Account to suspend
            
        Returns:
            Suspension message
        """
        return f"Account {account_number} has been suspended"

    def generate_financial_report(self) -> str:
        """
        Generates a financial report.
        
        Returns:
            Report status message
        """
        return "Financial Report Generated"


class Loan:
    """
    Represents a loan with an ID, amount, interest rate, and tenure.
    """
    
    def __init__(self, loan_id: str, account_number: str, amount: float, 
                 interest_rate: float, tenure: int):
        """
        Initialize Loan.
        
        Args:
            loan_id: Unique loan identifier
            account_number: Associated account number
            amount: Loan amount
            interest_rate: Annual interest rate
            tenure: Loan tenure in months
        """
        self.loan_id = loan_id
        self.account_number = account_number
        self.amount = amount
        self.interest_rate = interest_rate
        self.tenure = tenure
        self.remaining_balance = amount

    def make_payment(self, amount: float) -> bool:
        """
        Makes a loan payment if the amount is within the remaining balance.
        
        Args:
            amount: Payment amount
            
        Returns:
            True if payment successful, False otherwise
        """
        if amount <= 0 or amount > self.remaining_balance:
            return False
        
        self.remaining_balance -= amount
        return True

    def get_remaining_balance(self) -> float:
        """
        Returns the remaining balance of the loan.
        
        Returns:
            Remaining balance
        """
        return self.remaining_balance

    def calculate_interest(self) -> float:
        """
        Calculates interest on the remaining balance.
        
        Returns:
            Interest amount
        """
        return self.remaining_balance * (self.interest_rate / 100)

    def check_loan_eligibility(self, account_number: str, income: float, 
                               credit_score: int) -> bool:
        """
        Checks if an applicant is eligible for a loan.
        
        Args:
            account_number: Applicant's account number
            income: Annual income
            credit_score: Credit score
            
        Returns:
            True if eligible (income > 50k, credit_score > 650), False otherwise
        """
        return income > 50000 and credit_score > 650

    def restructure_loan(self, new_terms: dict) -> bool:
        """
        Restructures the loan with new terms.
        
        Args:
            new_terms: Dictionary with new tenure and/or interest_rate
            
        Returns:
            True if restructured successfully
        """
        self.tenure = new_terms.get("tenure", self.tenure)
        self.interest_rate = new_terms.get("interest_rate", self.interest_rate)
        return True
