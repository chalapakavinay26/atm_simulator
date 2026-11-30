def verify_pin(correct_pin, max_attempts=3):
    attempts = 0
    while attempts < max_attempts:
        entered_pin = input("Enter your 4-digit PIN: ").strip()
        if entered_pin == correct_pin:
            print("PIN verified successfully.\n")
            return True
        attempts += 1
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"Incorrect PIN. {remaining} attempt(s) remaining.\n")
    print("Too many incorrect PIN attempts. Card blocked for this session.")
    return False


def show_atm_menu():
    print("\n=== Simple ATM Simulator ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. View Transaction History")
    print("5. Exit")


def atm_simulator():
    pin = "1234"
    balance = 5000.0
    transactions = ["Initial balance: 5000.00"]

    if not verify_pin(pin):
        return

    while True:
        show_atm_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            print(f"\nCurrent Balance: {balance:.2f}")

        elif choice == "2":
            try:
                amount = float(input("Enter amount to deposit: "))
                if amount <= 0:
                    print("Deposit amount must be greater than 0.\n")
                    continue
            except ValueError:
                print("Invalid input! Please enter a numeric amount.\n")
                continue

            balance += amount
            transactions.append(f"Deposited: +{amount:.2f} | Balance: {balance:.2f}")
            print(f"Successfully deposited {amount:.2f}. New Balance: {balance:.2f}")

        elif choice == "3":
            try:
                amount = float(input("Enter amount to withdraw: "))
                if amount <= 0:
                    print("Withdrawal amount must be greater than 0.\n")
                    continue
                if amount > balance:
                    print("Insufficient balance!\n")
                    continue
            except ValueError:
                print("Invalid input! Please enter a numeric amount.\n")
                continue

            balance -= amount
            transactions.append(f"Withdrew: -{amount:.2f} | Balance: {balance:.2f}")
            print(f"Please collect your cash: {amount:.2f}. Remaining Balance: {balance:.2f}")

        elif choice == "4":
            print("\n--- Transaction History ---")
            for entry in transactions:
                print(f"- {entry}")

        elif choice == "5":
            print("Thank you for using Simple ATM Simulator.")
            break

        else:
            print("Invalid choice! Please select an option from 1 to 5.")


if __name__ == "__main__":
    atm_simulator()
