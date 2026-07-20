import sys
from datetime import datetime
from tracker import ExpenseTracker

def get_valid_amount() -> float:
    """
    Prompts user for amount, validating that it is a positive numeric decimal.
    Keeps looping until input is valid.
    """
    while True:
        amount_input = input("Enter Expense Amount: ").strip()
        try:
            amount = float(amount_input)
            if amount <= 0:
                print("--> [ERROR]: Amount must be a positive number greater than zero.")
                continue
            return amount
        except ValueError:
            print("--> [ERROR]: Invalid monetary value. Please enter a valid numerical decimal amount.")

def get_valid_date() -> str:
    """
    Prompts user for date in DD-MM-YYYY format, or auto-fills with current date if blank.
    Keeps looping until input is valid.
    """
    while True:
        date_input = input("Enter Expense Date (DD-MM-YYYY) or leave blank for today: ").strip()
        if not date_input:
            current_date_str = datetime.now().strftime("%d-%m-%Y")
            print(f"--> [SYSTEM]: Blank detected. Auto-assigned current timestamp date: {current_date_str}")
            return current_date_str
        
        try:
            # Strictly validate date matches DD-MM-YYYY format
            valid_date = datetime.strptime(date_input, "%d-%m-%Y")
            return valid_date.strftime("%d-%m-%Y")
        except ValueError:
            print("--> [ERROR]: Invalid date format. Please use strict DD-MM-YYYY format.")

def get_valid_id(prompt: str) -> int:
    """
    Prompts user for ID, validating that it is an integer.
    Keeps looping until input is valid.
    """
    while True:
        id_input = input(prompt).strip()
        try:
            return int(id_input)
        except ValueError:
            print("--> [ERROR]: Invalid ID. Please enter a valid integer number.")

def main():
    tracker = ExpenseTracker("expenses.csv")
    
    while True:
        print("\n=== PERSONAL EXPENSE TRACKER ===")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. View Summary Metrics")
        print("7. Exit & Save Data")
        
        choice = input("Choose option (1-7): ").strip()
        
        if choice == "1":
            print("\n--- ADD NEW EXPENSE ---")
            title = input("Enter Expense Title: ").strip()
            while not title:
                print("--> [ERROR]: Title cannot be empty.")
                title = input("Enter Expense Title: ").strip()
                
            amount = get_valid_amount()
            
            category = input("Enter Expense Category: ").strip()
            while not category:
                print("--> [ERROR]: Category cannot be empty.")
                category = input("Enter Expense Category: ").strip()
                
            date_str = get_valid_date()
            
            new_exp = tracker.add_expense(title, amount, category, date_str)
            print(f"\nSuccess: New record securely appended! [Generated ID: {new_exp.id}]")
            
        elif choice == "2":
            print("\n--- ALL EXPENSES ---")
            print(tracker.render_tabular_layout())
            
        elif choice == "3":
            print("\n--- SEARCH EXPENSE ---")
            if not tracker.get_all_expenses():
                print("No expenses tracked yet to search.")
                continue
            
            search_id = get_valid_id("Enter Expense ID to search: ")
            expense = tracker.search_expense(search_id)
            if expense:
                print("\nRecord Found:")
                print(f"ID       : {expense.id}")
                print(f"Title    : {expense.title}")
                print(f"Amount   : \u20b9{expense.amount:,.2f}")
                print(f"Category : {expense.category}")
                print(f"Date     : {expense.date}")
            else:
                print(f"--> [ERROR]: Expense with ID {search_id} not found.")
                
        elif choice == "4":
            print("\n--- UPDATE EXPENSE ---")
            if not tracker.get_all_expenses():
                print("No expenses tracked yet to update.")
                continue
                
            update_id = get_valid_id("Enter Expense ID to update: ")
            expense = tracker.search_expense(update_id)
            if not expense:
                print(f"--> [ERROR]: Expense with ID {update_id} not found.")
                continue
                
            print(f"\nEditing Expense [ID: {expense.id}]")
            
            new_title = input(f"Enter New Title (leave blank to keep current: \"{expense.title}\"): ").strip()
            if not new_title:
                new_title = None
                
            new_amount = None
            while True:
                amount_input = input(f"Enter New Amount (leave blank to keep current: \"{expense.amount}\"): ").strip()
                if not amount_input:
                    break
                try:
                    new_amount = float(amount_input)
                    if new_amount <= 0:
                        print("--> [ERROR]: Amount must be a positive number greater than zero.")
                        continue
                    break
                except ValueError:
                    print("--> [ERROR]: Invalid monetary value. Please enter a valid numerical decimal amount.")
                    
            new_category = input(f"Enter New Category (leave blank to keep current: \"{expense.category}\"): ").strip()
            if not new_category:
                new_category = None
                
            new_date = None
            while True:
                date_input = input(f"Enter New Date (DD-MM-YYYY) (leave blank to keep current: \"{expense.date}\"): ").strip()
                if not date_input:
                    break
                try:
                    valid_date = datetime.strptime(date_input, "%d-%m-%Y")
                    new_date = valid_date.strftime("%d-%m-%Y")
                    break
                except ValueError:
                    print("--> [ERROR]: Invalid date format. Please use strict DD-MM-YYYY format.")
                    
            tracker.update_expense(update_id, title=new_title, amount=new_amount, category=new_category, date=new_date)
            print("\nSuccess: Expense record updated successfully!")
            
        elif choice == "5":
            print("\n--- DELETE EXPENSE ---")
            if not tracker.get_all_expenses():
                print("No expenses tracked yet to delete.")
                continue
                
            delete_id = get_valid_id("Enter Expense ID to delete: ")
            
            # Request confirmation for safety
            confirm = input(f"Are you sure you want to permanently delete record {delete_id}? (y/n): ").strip().lower()
            if confirm in ['y', 'yes']:
                success = tracker.delete_expense(delete_id)
                if success:
                    print("\nSuccess: Expense record deleted successfully!")
                else:
                    print(f"--> [ERROR]: Expense with ID {delete_id} not found.")
            else:
                print("Deletion cancelled.")
                
        elif choice == "6":
            print("\n=================== FINANCIAL TELEMETRY DASHBOARD ===================")
            print("\n--- COMPREHENSIVE STATUS SUMMARY ---")
            total = tracker.get_total_expenses()
            count = len(tracker.get_all_expenses())
            print(f"Grand Combined Total Expenditures : \u20b9{total:,.2f}")
            print(f"Total Active Unique Tracked Items : {count} Records")
            
            print("\n--- DYNAMIC CATEGORY-WISE BREAKDOWN ---")
            breakdown = tracker.get_category_breakdown()
            if breakdown:
                for category, amount in breakdown.items():
                    print(f"{category:<15} : \u20b9{amount:,.2f}")
            else:
                print("No categories tracked yet.")
                
            print("\n" + tracker.render_text_chart())
            print("\n=========================================================")
            
        elif choice == "7":
            print("\nSaving data to disk...")
            tracker.save_to_csv()
            print("Data saved successfully. Thank you for using Personal Expense Tracker! Goodbye.")
            sys.exit(0)
            
        else:
            print("--> [ERROR]: Invalid option. Please select an option between 1 and 7.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Exiting...")
        sys.exit(0)
