
from bank.bank_system import BankSystem


def main():
    bank = BankSystem()

    while True:
        print("\n============ Bank Management System =============")
        print("1. Admin Login")
        print("2. Customer Login")
        print("3. Exit")

        choice = input("Enter Choice - ")
        if choice == "1":
            bank.admin_login()
        elif choice == "2":
            bank.costomer_login()
        elif choice == "3":
            print("Thank You For Choising Bank")
            break
        else:
            print("Invalid Choice")

if __name__ == "__main__":
    main()
    





