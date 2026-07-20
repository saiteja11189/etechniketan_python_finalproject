class Expense:
    """
    Blueprint for an individual expense transaction.
    """
    def __init__(self, expense_id: int, title: str, amount: float, category: str, date: str):
        self.id = expense_id
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date

    def to_dict(self) -> dict:
        """
        Converts the expense instance into a dictionary format for easy CSV serialization.
        """
        return {
            "id": self.id,
            "title": self.title,
            "amount": self.amount,
            "category": self.category,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Expense':
        """
        Creates an Expense instance from a dictionary.
        """
        return cls(
            expense_id=int(data["id"]),
            title=data["title"],
            amount=float(data["amount"]),
            category=data["category"],
            date=data["date"]
        )

    def __str__(self) -> str:
        return f"Expense(ID: {self.id}, Title: {self.title}, Amount: ₹{self.amount:.2f}, Category: {self.category}, Date: {self.date})"
