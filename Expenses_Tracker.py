#Expense Tracker Project

expenseslist = [] #List of expenses in form of dictionary
print("Welcome To Expense Tracker : Karcha kaam karo")

while True:
    print("===Menu===")
    print("1. Add Expenses")
    print("2. view All Expenses")
    print("3. View Total Kharcha")
    print("4. Exit")

    choice = int(input("Enter your choice : "))

    #Add Expenses

    if(choice==1):
        date = input(" kab kharcha kiya : ")
        category = input(" khonse type ka kharcha kiya : ")
        description = input(" thoda detail me batao : ")
        amount = float(input(" Total kharcha kitana hua : "))

        expense = {
            "date" : date,
            "category" : category,
            "description" : description,
            "amount": amount
        }

        expenseslist.append(expense)
        print(" \n Done bro . successfully expenses added")

    #View Expenses

    elif(choice==2):
        if(len(expenseslist)==0):
            print("Bro there is no expenses added ")
        else:
            print("==ye apka expenses==")
            count=1
            for eachkarcha in expenseslist:
                print(f"Kharcha Number {count} -> {eachkarcha["date"]}, {eachkarcha["category"]}, {eachkarcha["description"]}, {eachkarcha["amount"]}")
                count=count+1

    # View total kharcha 
    
    elif(choice==3):
        total=0
        for eachkarcha in expenseslist:
            total = total + eachkarcha["amount"]
        print("\n Total kharcha = ",total)

    #exit
    elif(choice==4):
        print("Dhanywad ")
        break
    else:
        print("invalid choice")
    




