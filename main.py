from atm_simulator import BankAccount


def read_positive_amount(prompt: str) -> float | None:
    """Safely read a numeric amount from user input."""
    raw_value = input(prompt).strip()
    try:
        amount = float(raw_value)
        return amount
    except ValueError:
        print("Invalid input. Please enter a valid number (for example, 250 or 100.50).")
        return None


def show_menu() -> None:
    """Display the ATM options."""
    print("\n" + "=" * 42)
    print("         AUTOMATED ATM SIMULATOR")
    print("=" * 42)
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. View Mini Statement")
    print("5. Exit")
    print("=" * 42)


def run_atm(account: BankAccount) -> None:
    """Run the continuous ATM loop until the user chooses to exit."""
    print(f"\nWelcome, {account.account_holder}!")

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            current_bal = account.check_balance()
            print(f"\nCurrent Account Balance: ${current_bal:.2f}")

        elif choice == "2":
            amount = read_positive_amount("Enter amount to deposit: $")
            if amount is not None:
                success, message = account.deposit(amount)
                print(f"\n{message}" if success else f"\n[Error] {message}")

        elif choice == "3":
            amount = read_positive_amount("Enter amount to withdraw: $")
            if amount is not None:
                success, message = account.withdraw(amount)
                print(f"\n{message}" if success else f"\n[Error] {message}")

        elif choice == "4":
            print("\n--- Mini Statement ---")
            if not account.transactions:
                print("No transactions performed yet.")
            else:
                for entry in account.transactions:
                    print(f"  - {entry}")
            print(f"Current Balance: ${account.check_balance():.2f}")

        elif choice == "5":
            print("\nThank you for using the ATM. Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select an option from 1 to 5.")


def main() -> None:
    user_account = BankAccount(account_holder="Demo User", balance=1000.0)
    run_atm(user_account)


if __name__ == "__main__":
    main()
