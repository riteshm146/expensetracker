import csv
from datetime import datetime

# File to store expenses
FILENAME = "expenses.csv"

# Create file if it doesn't exist
def initialize_file():
    try:
        with open(FILENAME, "x", newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])
    except FileExistsError:
        pass

# Add expense
def add_expense():
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    amount = float(input("Enter amount (₹): "))
    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILENAME, "a", newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("\n✅ Expense added successfully!\n")

# View all expenses
def view_expenses():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            print(f"\n{'Date':<20} {'Category':<15} {'Amount(₹)':<10} Description")
            print("-" * 60)
            for row in reader:
                print(f"{row[0]:<20} {row[1]:<15} {row[2]:<10} {row[3]}")
    except FileNotFoundError:
        print("\n⚠️ No expenses found! Please add one first.\n")

# Show total spent
def show_summary():
    total = 0
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                total += float(row[2])
        print(f"\n💵 Total Spent: ₹{total:.2f}\n")
    except FileNotFoundError:
        print("\n⚠️ No expenses to summarize.\n")

# Delete all expenses
def clear_data():
    confirm = input("⚠️ Are you sure you want to delete all data? (yes/no): ")
    if confirm.lower() == "yes":
        initialize_file()
        print("\n🗑️ All expenses cleared!\n")
    else:
        print("\nCancelled.\n")

# Main menu
def main():
    initialize_file()
    while True:
        print("==== 💰 Expense Tracker ====")
        print("1️⃣ Add Expense")
        print("2️⃣ View Expenses")
        print("3️⃣ View Total Summary")
        print("4️⃣ Clear All Data")
        print("5️⃣ Exit")
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            clear_data()
        elif choice == "5":
            print("\n👋 Exiting Expense Tracker. Bye!\n")
            break
        else:
            print("\n⚠️ Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
import csv
from datetime import datetime

# File to store expenses
FILENAME = "expenses.csv"

# Create file if it doesn't exist
def initialize_file():
    try:
        with open(FILENAME, "x", newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])
    except FileExistsError:
        pass

# Add expense
def add_expense():
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    amount = float(input("Enter amount (₹): "))
    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILENAME, "a", newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("\n✅ Expense added successfully!\n")

# View all expenses
def view_expenses():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            next(reader)  # Skip header
            print(f"\n{'Date':<20} {'Category':<15} {'Amount(₹)':<10} Description")
            print("-" * 60)
            for row in reader:
                print(f"{row[0]:<20} {row[1]:<15} {row[2]:<10} {row[3]}")
    except FileNotFoundError:
        print("\n⚠️ No expenses found! Please add one first.\n")

# Show total spent
def show_summary():
    total = 0
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                total += float(row[2])
        print(f"\n💵 Total Spent: ₹{total:.2f}\n")
    except FileNotFoundError:
        print("\n⚠️ No expenses to summarize.\n")

# Delete all expenses
def clear_data():
    confirm = input("⚠️ Are you sure you want to delete all data? (yes/no): ")
    if confirm.lower() == "yes":
        initialize_file()
        print("\n🗑️ All expenses cleared!\n")
    else:
        print("\nCancelled.\n")

# Main menu
def main():
    initialize_file()
    while True:
        print("==== 💰 Expense Tracker ====")
        print("1️⃣ Add Expense")
        print("2️⃣ View Expenses")
        print("3️⃣ View Total Summary")
        print("4️⃣ Clear All Data")
        print("5️⃣ Exit")
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            clear_data()
        elif choice == "5":
            print("\n👋 Exiting Expense Tracker. Bye!\n")
            break
        else:
            print("\n⚠️ Invalid choice! Try again.\n")

if __name__ == "__main__":
    main()
