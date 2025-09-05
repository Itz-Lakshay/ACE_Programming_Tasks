# Step 1: Store expenses using a dictionary (category -> total amount)
expenses = {}

# Function to add expense
def add_expense():
    try:
        amount = float(input("Enter expense amount: "))
        category = input("Enter category (e.g. Food, Travel, Shopping): ").capitalize()
        
        # Add expense to the category
        if category in expenses:
            expenses[category] += amount
        else:
            expenses[category] = amount
        print(f"✅ Added {amount} to {category}")
    except ValueError:
        print("❌ Invalid amount! Please enter a number.")

# Function to view total spent
def view_total():
    total = sum(expenses.values())
    print(f"\n💰 Total Spent: {total}\n")

# Function to view per-category breakdown
def view_breakdown():
    if not expenses:
        print("\n⚠️ No expenses recorded yet.\n")
        return
    
    print("\n📊 Expense Breakdown by Category:")
    for category, amount in expenses.items():
        print(f" - {category}: {amount}")
    print()

# Main loop
while True:
    print("\n===== Personal Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Total Spent")
    print("3. View Per-Category Breakdown")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ")
    
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_total()
    elif choice == "3":
        view_breakdown()
    elif choice == "4":
        print("👋 Exiting... Thank you for using Expense Tracker!")
        break
    else:
        print("❌ Invalid choice! Please select 1-4.")
