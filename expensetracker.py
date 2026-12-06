import csv, os, subprocess

def clear_console():
    # 'nt' indicates Windows; otherwise, assume Unix-based (macOS/Linux)
    command = "cls" if os.name == "nt" else "clear"
    subprocess.run(command, shell=True)

while True:
    try:
        print("====Expense Tracker====")
        print("1. Add Expense")
        print("2. Show Expenses")
        print("3. Show Total per Category")
        print("4. Exit")
        choices = int(input("Choose the number: "))

        if choices == 1:
            date = input("Date (YYYY-MM-DD): ")
            category = input("Category: ").strip().lower()
            item = input("Item: ")
            amount = int(input("Amount: "))

            with open("expenses.csv", "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([date, category, item, amount])

            print("Saved.")

        if choices == 2:
            with open("expenses.csv", newline="") as file:
                show = file.read()
                print(show)
        if choices == 3:
            totals = {}

            with open("expenses.csv", newline="") as file:
                for row in csv.DictReader(file):
                    category = row["category"]
                    amount = int(row["amount"])   # "15000" -> 15000
                    totals[category] = totals.get(category, 0) + amount

            for category, total in totals.items():
                print(category, total)

        if choices == 4:
            print("Thank You and Good Bye")
            break

        start_again = input("Do you want to start again? (y/N):")
        if start_again == "Y" or start_again == "y":
            clear_console()
            continue
        else:
            print("Thank You and Good Bye")
            break
    except ValueError:
        print("Invalid Input. Please enter a valid number.")
