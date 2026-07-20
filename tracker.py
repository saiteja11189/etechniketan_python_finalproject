import os
import csv
from expense import Expense

class ExpenseTracker:
    """
    Manager class representing the system brain.
    Controls CRUD logic and handles file serialization/deserialization.
    """
    def __init__(self, csv_filepath: str):
        self.csv_filepath = csv_filepath
        self.expenses = []
        self.load_from_csv()

    def get_next_id(self) -> int:
        """
        Generates a unique, auto-incremented ID starting from 101.
        """
        if not self.expenses:
            return 101
        return max(expense.id for expense in self.expenses) + 1

    def add_expense(self, title: str, amount: float, category: str, date: str) -> Expense:
        """
        Dynamically adds a new expense to memory.
        """
        next_id = self.get_next_id()
        new_expense = Expense(next_id, title, amount, category, date)
        self.expenses.append(new_expense)
        return new_expense

    def get_all_expenses(self) -> list:
        """
        Returns all tracked expenses.
        """
        return self.expenses

    def search_expense(self, expense_id: int) -> Expense:
        """
        Retrieves a single expense by its unique ID.
        """
        for expense in self.expenses:
            if expense.id == expense_id:
                return expense
        return None

    def update_expense(self, expense_id: int, title: str = None, amount: float = None, category: str = None, date: str = None) -> bool:
        """
        Dynamically updates specified fields of an existing expense in memory.
        """
        expense = self.search_expense(expense_id)
        if not expense:
            return False

        if title is not None:
            expense.title = title
        if amount is not None:
            expense.amount = amount
        if category is not None:
            expense.category = category
        if date is not None:
            expense.date = date
        return True

    def delete_expense(self, expense_id: int) -> bool:
        """
        Safely removes an expense record from the ledger.
        """
        expense = self.search_expense(expense_id)
        if expense:
            self.expenses.remove(expense)
            return True
        return False

    def get_total_expenses(self) -> float:
        """
        Calculates the live grand combined total of expenditures.
        """
        return sum(expense.amount for expense in self.expenses)

    def get_category_breakdown(self) -> dict:
        """
        Aggregates expenditures by category.
        """
        breakdown = {}
        for expense in self.expenses:
            cat = expense.category.strip().title()
            breakdown[cat] = breakdown.get(cat, 0.0) + expense.amount
        return breakdown

    def save_to_csv(self):
        """
        Serializes all in-memory expense records back to the disk.
        """
        try:
            with open(self.csv_filepath, mode='w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=["id", "title", "amount", "category", "date"])
                writer.writeheader()
                for expense in self.expenses:
                    writer.writerow(expense.to_dict())
        except Exception as e:
            print(f"--> [ERROR]: Failed to save records to disk: {e}")

    def load_from_csv(self):
        """
        Loads expense records from the CSV file back into the in-memory array.
        """
        self.expenses = []
        if not os.path.exists(self.csv_filepath):
            return

        try:
            with open(self.csv_filepath, mode='r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if row:
                        self.expenses.append(Expense.from_dict(row))
        except Exception as e:
            print(f"--> [WARNING]: Could not load data from CSV: {e}. Starting with an empty ledger.")

    def render_tabular_layout(self) -> str:
        """
        Renders a cleanly formatted tabular layout of the ledger.
        """
        if not self.expenses:
            return "No expenses tracked yet."

        header_id = "ID"
        header_title = "Title"
        header_amount = "Amount"
        header_category = "Category"
        header_date = "Date"

        # Tabular header and border lines
        layout = []
        border = "=" * 80
        layout.append(border)
        layout.append(f"{header_id:<6} | {header_title:<25} | {header_amount:<12} | {header_category:<15} | {header_date:<12}")
        layout.append("-" * 80)

        for expense in self.expenses:
            formatted_amount = f"\u20b9{expense.amount:,.2f}" # Rs Symbol
            layout.append(f"{expense.id:<6} | {expense.title:<25} | {formatted_amount:<12} | {expense.category:<15} | {expense.date:<12}")
        
        layout.append(border)
        return "\n".join(layout)

    def render_text_chart(self) -> str:
        """
        Generates a text-based horizontal bar chart visualizing the category breakdown.
        """
        breakdown = self.get_category_breakdown()
        total = self.get_total_expenses()
        if total == 0:
            return "No spending data available to display chart."

        layout = []
        layout.append("--- CATEGORY ALLOCATION CHART ---")
        max_label_len = max(len(cat) for cat in breakdown.keys()) if breakdown else 0
        
        for category, amount in sorted(breakdown.items(), key=lambda x: x[1], reverse=True):
            percentage = (amount / total) * 100
            # Generate horizontal bar using block character (max 20 blocks representing 100%)
            num_blocks = int(percentage / 5)
            bar = "■" * num_blocks + " " * (20 - num_blocks)
            layout.append(f"{category:<{max_label_len}} : [{bar}] {percentage:5.1f}% (\u20b9{amount:,.2f})")
            
        return "\n".join(layout)
