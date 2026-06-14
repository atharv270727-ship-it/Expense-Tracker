#Expence tracker project

expenceslist = []   #list of expence in form of dictionary
print("Welcome to Expence Tracker")

while True:
    print("====MENU====")
    print("1.Add Expense")
    print("2.View All Expence")
    print("3.View Total Expence")
    print("Exit")

    choice=int(input("Enter ur Choice: "))

    #Add Expense
    if(choice==1):
        date= input("Enter Date of Expence: ")
        category= input("Enter the Category of Expence: ")
        description= input("Give detail of Expence: ")
        amount= float(input("Enter the Amount of Expence: "))

        expence={
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenceslist.append(expence)
        print("\n Done bro. Expense is added succesfully")

    #2.Veiw all expences
    elif(choice==2):
        if(len(expenceslist)==0):
            print("No Expences data fornd")
        else:
            print("====This is Your all expence====")
            count=1
            for eachkharcha in expenceslist:
                print(f"kharcha number{count} ->{eachkharcha["date"]},{eachkharcha["category"]},{eachkharcha["description"]}, {eachkharcha["amount"]}")
                count = count + 1
                    
# 3.View Total Spending
    if(choice==3):
        total= 0
        for eachkharcha in expenceslist:
            total= total + eachkharcha["amount"]
            print(f"==== Total Spending: {total} ====")

#4. Exit
    elif (choice == 4):
        print("Bye bro!!..")
        break