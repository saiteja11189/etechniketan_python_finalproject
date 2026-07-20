import os
import unittest
from expense import Expense
from tracker import ExpenseTracker

class TestExpenseTracker(unittest.TestCase):
    def setUp(self):
        # Use a separate file name for testing to avoid overwriting main ledger
        self.test_csv = "test_expenses.csv"
        # Ensure it does not exist at start
        if os.path.exists(self.test_csv):
            os.remove(self.test_csv)
        self.tracker = ExpenseTracker(self.test_csv)

    def tearDown(self):
        # Clean up test file after running each test
        if os.path.exists(self.test_csv):
            os.remove(self.test_csv)

    def test_add_expense_generates_correct_ids(self):
        # Start at 101
        exp1 = self.tracker.add_expense("Lunch", 15.50, "Food", "20-07-2026")
        self.assertEqual(exp1.id, 101)
        self.assertEqual(exp1.title, "Lunch")
        self.assertEqual(exp1.amount, 15.50)
        self.assertEqual(exp1.category, "Food")
        self.assertEqual(exp1.date, "20-07-2026")

        # Auto-increment
        exp2 = self.tracker.add_expense("Subway", 10.00, "Food", "20-07-2026")
        self.assertEqual(exp2.id, 102)

    def test_search_expense(self):
        exp1 = self.tracker.add_expense("Lunch", 15.50, "Food", "20-07-2026")
        found = self.tracker.search_expense(101)
        self.assertIsNotNone(found)
        self.assertEqual(found.title, "Lunch")

        not_found = self.tracker.search_expense(999)
        self.assertIsNone(not_found)

    def test_update_expense(self):
        exp1 = self.tracker.add_expense("Lunch", 15.50, "Food", "20-07-2026")
        
        # Partial update
        success = self.tracker.update_expense(101, title="Dinner", amount=25.00)
        self.assertTrue(success)
        
        updated = self.tracker.search_expense(101)
        self.assertEqual(updated.title, "Dinner")
        self.assertEqual(updated.amount, 25.00)
        # Category and date should remain same
        self.assertEqual(updated.category, "Food")
        self.assertEqual(updated.date, "20-07-2026")

        # Update non-existent
        success_fail = self.tracker.update_expense(999, title="Nothing")
        self.assertFalse(success_fail)

    def test_delete_expense(self):
        exp1 = self.tracker.add_expense("Lunch", 15.50, "Food", "20-07-2026")
        self.assertEqual(len(self.tracker.get_all_expenses()), 1)

        success = self.tracker.delete_expense(101)
        self.assertTrue(success)
        self.assertEqual(len(self.tracker.get_all_expenses()), 0)

        # Delete non-existent
        success_fail = self.tracker.delete_expense(101)
        self.assertFalse(success_fail)

    def test_totals_and_breakdowns(self):
        self.tracker.add_expense("Lunch", 10.00, "Food", "20-07-2026")
        self.tracker.add_expense("Train", 5.00, "Transport", "20-07-2026")
        self.tracker.add_expense("Dinner", 20.00, "Food", "20-07-2026")

        self.assertEqual(self.tracker.get_total_expenses(), 35.00)
        
        breakdown = self.tracker.get_category_breakdown()
        self.assertEqual(breakdown["Food"], 30.00)
        self.assertEqual(breakdown["Transport"], 5.00)

    def test_file_persistence_save_load(self):
        # Add a couple of records
        self.tracker.add_expense("Lunch", 10.00, "Food", "20-07-2026")
        self.tracker.add_expense("Rent", 1200.00, "Rent", "01-07-2026")

        # Save to file
        self.tracker.save_to_csv()
        self.assertTrue(os.path.exists(self.test_csv))

        # Instantiate another tracker loading from the same CSV
        tracker2 = ExpenseTracker(self.test_csv)
        self.assertEqual(len(tracker2.get_all_expenses()), 2)
        
        exp1 = tracker2.search_expense(101)
        self.assertIsNotNone(exp1)
        self.assertEqual(exp1.title, "Lunch")
        self.assertEqual(exp1.amount, 10.00)
        
        exp2 = tracker2.search_expense(102)
        self.assertIsNotNone(exp2)
        self.assertEqual(exp2.title, "Rent")
        self.assertEqual(exp2.amount, 1200.00)

if __name__ == "__main__":
    unittest.main()
