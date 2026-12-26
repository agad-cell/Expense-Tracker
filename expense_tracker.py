print('''Expense Tracker
1) Add Expense
2) List Expenses
3) Total Spent
4) Spending by Category
5) Show one Category
6) Quit''')

expense=[]


while True:
    
    user_value = int(input("Choose a option between 1-6 "))
    if user_value == 1:
        ex_name = input("Enter the expense name: ")
        amount = int(input("Enter the amount: "))
        category = input("Which category it belongs too: ")
        detail = {
            "name": ex_name,
            "amount": amount,
            "category": category
        }
        expense.append(detail)
    elif user_value==2:
        for key in expense:
            print(key)
        # print("your list", expense)
    elif user_value==3:
        total=0
        for i in expense:
            total+=i["amount"]
            print(f"You spent {i["amount"]} on {i["name"]}")
        print("Your total spending is:", total)
    elif user_value==4:
        for i in expense:
            print(f"you spent {i["amount"]} on category {i["category"]}")
    elif user_value==5:
        user_category=input("Which category expenses do you want to see? ")
        for i in expense:
            if i["category"]==user_category:
             print(i)
    elif user_value==6:
        print("Thank You For Using My Expense Tracker")
        break
    else:
        print("Wrong choice")

