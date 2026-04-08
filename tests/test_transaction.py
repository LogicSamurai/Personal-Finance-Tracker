from token import EQUAL
import unittest
from models.transaction import Transaction


class TestTransaction(unittest.TestCase):
    def test_create_transaction(self):
        txn = Transaction(
            id="txn_001",
            amount=500.50,
            type="expense",
            category="Food",
            description="Groceries",
            date="2024-04-08",
            created_at="2024-04-08T10:30:00"
        )
        assert txn.amount == 500.50
        assert txn.type == "expense"
        assert txn.category == "Food"
    
    
    def test_printTransaction(self):
        txn = Transaction(
            id="txn_001",
            amount=500.50,
            type="expense",
            category="Food",
            description="Groceries",
            date="2024-04-08",
            created_at="2024-04-08T10:30:00"
        )
        
        self.assertEqual(str(txn),"500.5 - expense - Food")

if __name__ == "__main__":
    unittest.main()