
# INPUT VALIDATION

def get_valid_amount(message):
    while True:
        try:
            amount = float(input(message))
            if amount <= 0:
                print("Amount cannot be less than one. Please try again.")
            else:
                return amount
        except ValueError:
            print("Invalid input. Please enter a numeric amount.")

def get_budget():
    print("\n--- MONTHLY INCOME ---")
    budget = get_valid_amount("Enter your monthly income (NGN): ")
    return budget

def add_expenses():
    print("\n--- MONTHLY EXPENSES ---")
    print("Enter your expense names one at a time.")
    print("Type 'done' when you have finished.\n")
    expenses = []
    while True:
        name = input("Enter expense name: ").strip()

        # Check if the user wants to finish
        if name.lower() == "done":
            break

        # Check if the expense name is empty
        if name == "":
            print("The name cannot be empty. Please try again.")
            continue
        amount = get_valid_amount(f"Enter the amount for {name} (NGN): ")

        # Save the expense name and amount
        expenses.append({"name": name,"amount": amount})
        print(f"{name} added successfully!\n")
    return expenses
   
def calculate_remaining(budget, expenses):
    total_expenses = sum(expense["amount"] for expense in expenses)
    balance = budget - total_expenses
    return total_expenses, balance

def display_summary(budget, expenses, total_expenses, balance):
    print("\n========== BUDGET SUMMARY ==========")
    print(f"Monthly Income:  NGN {budget:,.2f}")
    print("\nYour Expenses:")

    if len(expenses) == 0:
        print("No expenses recorded.")
    else:
        for expense in expenses:
            print(f"{expense['name']}: "f"NGN {expense['amount']:,.2f}")
    print("------------------------------------")

    print(f"Total Expenses:  NGN {total_expenses:,.2f}")
    print(f"Remaining Balance: NGN {balance:,.2f}")

 # Calculate savings rate
    if budget > 0:
        savings_rate = (balance / budget) * 100
        print(f"Savings Rate: {savings_rate:.2f}%")
    else:
        print("Savings Rate: N/A (income is zero)")

# Warn if expenses exceed income
    if total_expenses > budget:
        print("\nWARNING: Your expenses exceed your income!")
        print("You are spending more than you earn.")

    print("====================================")


def main():
    print("WELCOME TO YOUR MONTHLY BUDGET TRACKER")

    # Get monthly income
    budget = get_budget()

    # Get monthly expenses
    expenses = add_expenses()

    # Calculate expenses and remaining balance
    total_expenses, balance = calculate_remaining(
        budget, expenses
    )

    # Display the final summary
    display_summary(
        budget,
        expenses,
        total_expenses,
        balance
    )

# Run the program
if __name__ == "__main__":
    main()