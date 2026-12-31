# Expense Management System

A simple command-line Expense Management System built with Python. This project allows users to record expenses, calculate total spending, view category-wise expenses, and identify their most expensive transaction.

## Features

- **Add Expense:** Record an expense with its category and amount.
- **Input Validation:** Prevent invalid numeric input and negative amounts.
- **Calculate Total Expenses:** Calculate the total amount of all recorded expenses.
- **Category-wise Expenses:** Calculate total spending for a specific category.
- **Most Expensive Transaction:** Identify the transaction with the highest amount.
- **Interactive Menu:** Navigate through the application using a simple command-line menu.

## Technologies Used

- Python 3
- Built-in Python Functions
- Lists and Dictionaries
- Functions
- Loops and Conditional Statements
- Exception Handling
- Lambda Functions

## Project Structure

```text
project01_expense_tracker/
│
├── main.py
└── README.md
```

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/ahmedfarazse/python-problem-solving.git
```

### 2. Navigate to the Project Directory

```bash
cd python-problem-solving/mini-projects/project01_expense_tracker
```

### 3. Run the Application

```bash
python main.py
```

## How to Use

After running the program, the following menu will appear:

```text
Expense Management System

1. Add Expense
2. Calculate Total Expenses
3. Calculate Category-wise Expenses
4. Identify Most Expensive Transaction
5. Exit
```

Select an option by entering its corresponding number.

### Example

```text
Expense Management System

1. Add Expense
2. Calculate Total Expenses
3. Calculate Category-wise Expenses
4. Identify Most Expensive Transaction
5. Exit

Enter your choice (1-5): 1

Enter expense category: Food
Enter expense amount: 500

Expense added: Food - $500.00
```

## Learning Objectives

Through this project, I practiced:

- Breaking a problem into smaller functions.
- Working with lists and dictionaries.
- Using loops and conditional statements.
- Handling invalid user input with `try-except`.
- Performing calculations using `sum()` and `max()`.
- Filtering dictionary records based on specific conditions.
- Building an interactive command-line application.

## Future Improvements

- Display all recorded expenses.
- Save expenses permanently using JSON or CSV files.
- Add expense deletion and editing functionality.
- Generate monthly expense reports.
- Implement category-based filtering.
- Add a graphical user interface.

## Author

**Ahmed Faraz**

BS Software Engineering Student

GitHub: [@ahmedfarazse](https://github.com/ahmedfarazse)

---

*This project was developed as part of my daily Python problem-solving practice.*