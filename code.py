expenses=[]
categories=["food","transport","entertainment","shopping","bills","others"]
while True:                                          
  print("="*40)
  print("PERSONAL EXPENSE TRACKER".center(40))       #Alignment
  print("="*40)
  print("1.Add New Expense")
  print("2.View All Expenses")
  print("3.Category Summary")
  print("4.Set/Check Budget")
  print("5.Search Expenses")
  print("6.Exit")
  print("="*40)
  choice=int(input("Enter your choice(1-6): "))


  if choice==1:
   print("===Add new expense===")
   print(f"Avalable categories:{(',').join(categories)}")
   category=input("Enter category:")
   amount=float(input("Enter amount:"))
   desc=input("Enter description: ")
   expense={}
   expense["category"]=category
   expense["amount"]=amount
   expense["desc"]=desc
   expenses.append(expense)
   print("Expense added successfully!")
   

  elif choice==2:
    print("---All expenses---")
    count=1
    sum=0
    for i in expenses:
        print(f"#{count}|{i['category']}|{i['amount']}|{i['desc']}")
        count=count+1
        sum=sum+i['amount']
    print("-"*40)
    print(f"Total Expenses:{sum}")


  elif choice==3:
    temp_cat={}
    for i in categories:
      temp_cat[i]=0
    print("---Category Summary---")
    sum=0
    for i in expenses:
      item=i["category"]
      price=i["amount"]
      temp_cat[item]=temp_cat[item]+price
    for i,j in temp_cat.items():
      if j !=0:
        print(i,":",j)
        sum=sum+j
    print("-"*40)
    print(f"Total:{sum}")


  elif choice==4:
    total_exp=0
    budget=float(input("Please enter your budget: "))
    for i in expenses:
      total_exp=total_exp+i["amount"]
    if budget>total_exp:
      print(f"You can still spend RS.{budget-total_exp}")
    else:
      print(f"You are ove buget by Rs.{total_exp-budget}")


  elif choice==5:
    select=input("Search by? (category/amount/description) ")
    if select=="category":
      find=input(f"Enter your desired category: ")
      for i in expenses:
        if i["category"]==find:
           print(i['category'],i['amount'],i['desc'])
    elif select=="amount":
          find=float(input(f"Enter your desired amount: "))
          for i in expenses:
            if i["amount"]==find:
             print(i['category'],i['amount'],i['desc'])
    elif select=="description":
          find=input(f"Enter your desired description: ")
          for i in expenses:
            if i["desc"]==find:
             print(i['category'],i['amount'],i['desc'])
    else:
          print("Enter a valid input")

  elif choice==6:                         #For exiting
    print("Thank You for Visiting!")
    break

  else:
    print("Enter a valid option")