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

        while True:
            ex_name = input("Enter the expense name: ").strip()
            category = input("Which category it belongs too: ").strip()
            if category == "" or ex_name=="":
                    print("don't leave category and expense name empty")
                    continue
            if not ex_name.isalpha() or not category.isalpha():
                    print("Kindly enter a correct name")
                    continue
            break

        while True:
              amount = float(input("Enter the amount: "))
              if amount<=0:
                print("Kindly don't enter a negative or 0 number")
              else: 
                  break
        
        
        
        detail = {
            "name": ex_name,
            "amount": amount,
            "category": category
        }
        expense.append(detail)
       
    
    elif user_value==2:
        for key in expense:
            print(f"Expense: {key["name"]}")
            print(f"Amount: {key["amount"]}")
            print(f"Category: {key["category"]}")
            print("----------------------")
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

