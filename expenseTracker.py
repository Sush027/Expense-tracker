#Expense tracker
records=[]

#Record income

def record_income():
    amount = float(input("Enter income amount: "))
    category = input("Enter income category: ")

    records.append({
        "type": "income",
        "amount": amount,
        "category": category
    })

    print("Income Added Successfully!")

#Record expense
def record_expense():
    amount= float(input("Enter expense amount: "))
    category = input("Enter expense category: ")

    records.append({
        "type" : "expense", 
        "amount" : amount,
        "category" : category
    })
    print("Expense Added Successfully!")

#Monthly summary

def monthly_summary():

    income=0
    expense=0

    for record in records:

        if record ["type"]=="income":
            income += record ["amount"]

        else:
            expense += record ["amount"]

    print("Monthly Summary:")
    print("Total Income: ₹", income) 
    print("Total Expense: ₹", expense)
    print("balance: ₹", income-expense)

#search record by category
def search():
    category = input("Enter category to search: ")

    found = False

    for record in records:
        if record["category"].lower() == category.lower():

            print("\nType:", record["type"])
            print("Amount: ₹", record["amount"])
            print("Category:", record["category"])

            found = True

        if found == False:
            print("No records found for the category:", category)

#save record
def save_records():
    file = open("expense_records.txt", "w")

    for record in records:
        file.write("Type: " + record["type"] + "\n" )
        file.write("Amount: Rs" + str(record["amount"]) + "\n")
        file.write("Category: " + record["category"] + "\n")

        file.write("-----------------------------\n")

    file.close()
    print("Records Saved Successfully!")

#menu
while True:
    print("\n Expense Tracker Menu:")
    print("1. Record Income")
    print("2. Record Expense")
    print("3. Monthly Summary")
    print("4. Search Records by Category")
    print("5. Save Records")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        record_income()
    elif choice == "2":
        record_expense() 
    elif choice == "3":
        monthly_summary()
    elif choice == "4":
        search()   
    elif choice == "5":
        save_records()
    elif choice == "6":
        print("Exiting Expense Tracker. Goodbye!")
        break   
    else:
        print("Invalid choice. Please try again.")       