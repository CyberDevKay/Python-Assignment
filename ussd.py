code = input("Dial a USSD code: ")

if code == "*123#":
    print("Welcome to Kay's USSD Simulator")
    print("1. Buy Airtime")
    print("2. Buy Data")
    print("3. Transfer Money")
    print("0. Exit")

    choice = input("Select an Option: ").strip()
    if choice == "1":
        print("Select Network:")
        print("1. Glo")
        print("2. Airtel")
        print("3. MTN")
        network = input("Enter network option: ").strip()

        if network == "1":
            print("Select Amount:")
            print("1. 1000")
            print("2. 500")
            print("3. 200")
            print("4. 100")
            print("5. 50")
            print("0. Exit")
            amount = input("Enter amount option: ").strip()

            if amount in {"1", "2", "3", "4", "5"}:
                number = input("Enter phone number: ").strip()
                print("Airtime successfully sent to", number)
            elif amount == "0":
                print("Transaction cancelled.")
            else:
                print("Invalid amount option.")
        elif network == "2":
            print("Select Amount:")
            print("1. 1000")
            print("2. 500")
            print("3. 200")
            print("4. 100")
            print("5. 50")
            print("0. Exit")
            amount = input("Enter amount option: ").strip()

            if amount in {"1", "2", "3", "4", "5"}:
                number = input("Enter phone number: ").strip()
                print("Airtime successfully sent to", number)
            elif amount == "0":
                print("Transaction cancelled.")
            else:
                print("Invalid amount option.")
        elif network == "3":
            print("Select Amount:")
            print("1. 1000")
            print("2. 500")
            print("3. 200")
            print("4. 100")
            print("5. 50")
            print("0. Exit")
            amount = input("Enter amount option: ").strip()

            if amount in {"1", "2", "3", "4", "5"}:
                number = input("Enter phone number: ").strip()
                print("Airtime successfully sent to", number)
            elif amount == "0":
                print("Transaction cancelled.")
            else:
                print("Invalid amount option.")
        else:
            print("Invalid network selection.")
    elif choice == "2":
        print("Select Network:")
        print("1. Glo")
        print("2. Airtel")
        print("3. MTN")
        network = input("Enter network option: ").strip()

        if network in {"1", "2", "3"}:
            print("Select Data Plan:")
            print("1. 500MB")
            print("2. 1GB")
            print("3. 2GB")
            print("4. 5GB")
            print("0. Exit")
            plan = input("Enter data plan option: ").strip()

            if plan in {"1", "2", "3", "4"}:
                number = input("Enter phone number: ").strip()
                print("Data successfully purchased for", number)
            elif plan == "0":
                print("Transaction cancelled.")
            else:
                print("Invalid data plan option.")
        else:
            print("Invalid network selection.")
    elif choice == "3":
        print("Transfer Money")
        print("1. Bank Transfer")
        print("2. Mobile Transfer")
        print("0. Exit")
        transfer_type = input("Select transfer option: ").strip()

        if transfer_type == "1":
            print("Select Bank:")
            print("1. First Bank")
            print("2. Access Bank")
            print("3. UBA")
            print("4. GTCO Bank")
            print("5. Moniepoint")
            print("0. Exit")
            bank = input("Enter bank option: ").strip()

            if bank in {"1", "2", "3", "4", "5"}:
                account_number = input("Enter account number: ").strip()
                amount = input("Enter amount: ").strip()
                print("Transfer of", amount, "to account", account_number, "was successful.")
            elif bank == "0":
                print("Transaction cancelled.")
            else:
                print("Invalid bank option.")
        elif transfer_type == "2":
            recipient = input("Enter recipient phone number: ").strip()
            amount = input("Enter amount: ").strip()
            print("Transfer of", amount, "to", recipient, "was successful.")
        elif transfer_type == "0":
            print("Transaction cancelled.")
        else:
            print("Invalid transfer option.")
    elif choice == "0":
        print("Goodbye.")
    else:
        print("Invalid menu option.")
else:
    print("Invalid USSD code. Please dial *123#.")
