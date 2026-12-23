print("==========EXPENSE TRACKER==========")
print("""
1.Add expense
2.View all expenses
3.View total expenses
3.Exit""")

while True:
    user_choice = int(input("Enter your choice: "))
    if user_choice==1:
        choice = input("Enter expense name: ")
        amount = int(input("Enter expense name: "))

        print("Expense added successfully")
        