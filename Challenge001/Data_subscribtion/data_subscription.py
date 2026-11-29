# Internet Data Subscription System
# Engineered by Omonire (github.com/omonire)

print("Welcome to Techsphere Data Subscription System")

balance = 5000

while True:
    print("")
    print("Main Menu")
    print("1. View Data Plans")
    print("2. Buy Data Plan")
    print("3. Check Account Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("")
        print("Available Data Plans")
        print("1. 500MB - N200")
        print("2. 1GB   - N500")
        print("3. 2GB   - N1000")
        print("4. 5GB   - N2000")

    elif choice == "2":
        print("")
        print("Select a Data Plan")
        print("1. 500MB - N200")
        print("2. 1GB   - N500")
        print("3. 2GB   - N1000")
        print("4. 5GB   - N2000")

        plan_choice = input("Enter plan number: ")

        if plan_choice == "1":
            plan_name = "500MB"
            plan_price = 200
        elif plan_choice == "2":
            plan_name = "1GB"
            plan_price = 500
        elif plan_choice == "3":
            plan_name = "2GB"
            plan_price = 1000
        elif plan_choice == "4":
            plan_name = "5GB"
            plan_price = 2000
        else:
            plan_name = ""
            plan_price = 0

        if plan_price == 0:
            print("Invalid plan selection.")
        else:
            if balance >= plan_price:
                balance = balance - plan_price
                print("You have successfully purchased " + plan_name + ".")
                print("Amount deducted: N" + str(plan_price))
                print("Remaining balance: N" + str(balance))
            else:
                print("Insufficient balance. You cannot buy " + plan_name + ".")
                print("Your balance: N" + str(balance))

    elif choice == "3":
        print("")
        print("Your account balance is: N" + str(balance))

    elif choice == "4":
        print("Thank you for using Techsphere Data Subscription System. Goodbye!")
        break

    else:
        print("Invalid menu selection. Please try again.")
