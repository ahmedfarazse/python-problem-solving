# Expense Management System

expenses = []
def add_expense():
    category = input("Enter expense category: ")
    while True:
        try:
            amount = float(input("Enter expense amount: "))
            if amount < 0:
                print("Amount cannot be negative. Please enter a valid amount.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a numeric value for the amount.")
    
    expenses.append({"category": category, "amount": amount})
    print(f"Expense added: {category} - ${amount:.2f}")

def calculate_total_expenses():
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total expenses: ${total:.2f}")

def calculate_category_expenses():
    category = input("Enter category to calculate total expenses: ")
    total = sum(expense["amount"] for expense in expenses if expense["category"] == category)
    print(f"Total expenses for category '{category}': ${total:.2f}")

def identify_most_expensive_transaction():
    if not expenses:
        print("No expenses recorded.")
        return
    most_expensive = max(expenses, key=lambda x: x["amount"])
    print(f"Most expensive transaction: {most_expensive['category']} - ${most_expensive['amount']:.2f}")

def main():
    while True:
        print("\nExpense Management System")
        print("1. Add Expense")
        print("2. Calculate Total Expenses")
        print("3. Calculate Category-wise Expenses")
        print("4. Identify Most Expensive Transaction")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            calculate_total_expenses()
        elif choice == '3':
            calculate_category_expenses()
        elif choice == '4':
            identify_most_expensive_transaction()
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please select a valid option.")

def run_expense_tracker():
    main()

if __name__ == "__main__":
    run_expense_tracker()

