# Step 1: Define available items in vending machine (Item -> Price)
items = {
    "Coke": 40,
    "Chips": 30,
    "Water": 20,
    "Juice": 50,
    "Chocolate": 60
}

# Step 2: Create cart and balance
cart = []
balance = 0

# Function to show available items
def show_items():
    print("\n=== Available Items ===")
    for idx, (item, price) in enumerate(items.items(), start=1):
        print(f"{idx}. {item} - ₹{price}")
    print()

# Function to add item to cart
def add_to_cart():
    show_items()
    choice = input("Enter item name to add to cart: ").capitalize()
    if choice in items:
        cart.append(choice)
        print(f"✅ {choice} added to cart.")
    else:
        print("❌ Invalid item name. Try again.")

# Function to view cart
def view_cart():
    if not cart:
        print("\n🛒 Your cart is empty.\n")
        return
    print("\n🛒 Items in your cart:")
    total = 0
    for item in cart:
        print(f"- {item} (₹{items[item]})")
        total += items[item]
    print(f"Total: ₹{total}\n")

# Function to insert money
def insert_money():
    global balance
    try:
        amount = int(input("Insert money (₹): "))
        if amount > 0:
            balance += amount
            print(f"💵 Current balance: ₹{balance}")
        else:
            print("❌ Amount must be greater than 0.")
    except ValueError:
        print("❌ Invalid input. Enter a number.")

# Function to checkout
def checkout():
    global balance
    if not cart:
        print("\n⚠️ Cart is empty! Add items first.\n")
        return
    
    total = sum(items[item] for item in cart)
    print(f"\n🛒 Total Bill: ₹{total}")
    print(f"💵 Your Balance: ₹{balance}")
    
    if balance < total:
        print("❌ Insufficient balance! Please insert more money.")
        return
    
    # Deduct balance
    balance -= total
    print("\n🎉 Purchase successful! Enjoy your items:")
    for item in cart:
        print(f"- {item}")
    print(f"💰 Change returned: ₹{balance}\n")
    
    # Reset cart and balance
    cart.clear()
    balance = 0

# Main loop
while True:
    print("===== Virtual Vending Machine =====")
    print("1. View Items")
    print("2. Add Item to Cart")
    print("3. View Cart")
    print("4. Insert Money")
    print("5. Checkout")
    print("6. Exit")
    
    choice = input("Choose an option (1-6): ")
    
    if choice == "1":
        show_items()
    elif choice == "2":
        add_to_cart()
    elif choice == "3":
        view_cart()
    elif choice == "4":
        insert_money()
    elif choice == "5":
        checkout()
    elif choice == "6":
        print("👋 Exiting... Thank you for using the Vending Machine!")
        break
    else:
        print("❌ Invalid choice! Please select 1-6.\n")
