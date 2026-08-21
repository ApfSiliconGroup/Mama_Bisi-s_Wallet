"""
customers here
"""
customers = {}



def register_customer():
    """Register customer"""
    phone = input("Enter phone number: ")
    secret_code = input("Create password: ")

    if phone in customers:
        print("Customer already exists.")
        return

    customers[phone] = {
        "secret_code": secret_code,
        "balance": 0,
        "transactions": [],
        "wrong_attempts": 0,
        "locked": False
    }

    print("You have registered successfully.")



def login():
    """ Login customer """

    phone = input("Enter phone number: ")

    if phone not in customers:
        print("Customer not found.")
        return

    customer = customers[phone]

    """ Check if account is locked """
    if customer["locked"]:
        print("This account is locked.")
        return

    secret_code = input("Enter secret code: ")

    """ Allow only 3 attempts"""
    if secret_code != customer["secret_code"]:
        customer["wrong_attempts"] += 1

        if customer["wrong_attempts"] >= 3:
            customer["locked"] = True
            print("Too many wrong attempts.")
            print("Your account is now locked.")
            return

        attempts_left = 3 - customer["wrong_attempts"]

        print("Wrong secret code.")
        print("Attempts left:", attempts_left)
        return

    """ Correct password """
    customer["wrong_attempts"] = 0

    print("Login successful.")

    customer_menu(phone)


def customer_menu(phone):
    """ This function displays customer menu"""

    while True:
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Transfer")
        print("4. Check Balance")
        print("5. Transaction History")
        print("6. Logout")

        choice = input("Choose an option: ")

        """ Deposit money """
        if choice == "1":

            while True:
                try:
                    amount = float(
                        input("Enter amount to deposit: NGN")
                    )

                    if amount <= 0:
                        print(
                            "Please enter an amount greater than zero."
                        )
                        continue

                    break

                except ValueError:
                    print(
                        "Please enter a valid number."
                    )

            customers[phone]["balance"] += amount

            customers[phone]["transactions"].append(
                f"Deposited ₦{amount:.2f}"
            )

            print("Deposit successful.")
            print(
                f"New balance: "
                f"NGN{customers[phone]['balance']:.2f}"
            )

            """ WITHDRAW MONEY """
        elif choice == "2":

            while True:
                try:
                    amount = float(
                        input("Enter amount to withdraw: ₦")
                    )

                    if amount <= 0:
                        print(
                            "Please enter an amount greater than zero."
                        )
                        continue

                    break

                except ValueError:
                    print(
                        "Please enter a valid number."
                    )

                """ Balance Check """
            if amount > customers[phone]["balance"]:

                print(
                    "Insufficient balnance."
                )

            else:

                customers[phone]["balance"] -= amount

                customers[phone]["transactions"].append(
                    f"Withdrew NGN{amount:.2f}"
                )

                print("Withdrawal successful.")

                print(
                    f"New balance: "
                    f"NGN{customers[phone]['balance']:.2f}"
                )

            """ Withdraw money """
        elif choice == "3":

            receiver = input(
                "Enter receiver's phone number: "
            )

            """ Checking whether customer exists """
            if receiver not in customers:

                print(
                    "That customer is not registered."
                )
                continue

            
            while True:

                try:

                    amount = float(
                        input("Enter amount to send: NGN")
                    )

                    if amount <= 0:

                        print(
                            "Please enter an amount greater than zero."
                        )
                        continue

                    break

                except ValueError:

                    print(
                        "Please enter a valid number."
                    )

            """ Check sender's balance """
            if amount > customers[phone]["balance"]:

                print(
                    "You do not have enough money."
                )

            else:

                customers[phone]["balance"] -= amount

                customers[receiver]["balance"] += amount
                
                customers[phone]["transactions"].append(
                    f"Sent NGN{amount:.2f} to {receiver}"
                )
                
                customers[receiver]["transactions"].append(
                    f"Received NGN{amount:.2f} from {phone}"
                )
                print("Transfer successful.")

                print(
                    f"New balance: "
                    f"NGN{customers[phone]['balance']:.2f}"
                )

            """ Balance Checking """
        elif choice == "4":

            balance = customers[phone]["balance"]

            print(
                f"\nYour balance is: NGN{balance:.2f}"
            )

            """ History of money """
        elif choice == "5":

            transactions = customers[phone]["transactions"]

            

        elif choice == "6":

            print("You have been logged out.")
            break


        else:

            print(
                "Invalid option. Please choose 1-6."
            )

"""
Main
"""

while True:

    print("   WALLET")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":

        register_customer()

    elif choice == "2":

        login()

    elif choice == "3":

        print(
            "Thank you for using Mama Bisi's Wallet."
        )
        break

    else:

        print(
            "Invalid option. Please choose 1, 2 or 3."
        )