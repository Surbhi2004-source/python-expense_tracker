print("==========EXPENSE TRACKER==========")
print("""
1.Add expense
2.View all expenses
3.View total expenses
4.Exit""")

expense_list = []
expense_amount = []

while True:
    user_choice = int(input("Enter your choice: "))
    if user_choice==1:
        choice = input("Enter expense name: ")
        expense_list.append(choice)
        amount = float(input("Enter expense amount: "))
        expense_amount.append(amount)

        print("Expense added successfully!!!")

    elif user_choice==2:
        if len(expense_list)==0:
             print("No expenses added yet")

        else:
             print("Your choices are:-")
             for i in range(len(expense_list)):
                  print(expense_list[i], ":" ,expense_amount[i])

    elif user_choice==3:
            total_expense = (sum(expense_amount))
            print(f'The total expenses are {total_expense}')

    elif user_choice == 4:
        print("Ok bye")  
        break 

    else:
        print("Not valid input")
        
            