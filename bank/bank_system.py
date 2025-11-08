from .account import Account
class BankSystem:
    def __init__(self):
        self.admin_username = "admin"
        self.admin_password = "admin@123"
        self.accounts = {}
    
    def create_account(self):
        account_number = input("Enter Account Number - ")
        if account_number in self.accounts:
            print("Account Already Exists....")
            return
        name = input("Enter Account Holder Name - ")
        pin = input("Set 4-Digit Pin - ")
        self.accounts[account_number] = Account(account_number,name,pin)
        print("Account Created Successfully....")












    def admin_login(self):
        username= input("Enter Username -")
        password= input("Enter Password -")

        if username==self.admin_username and password==self.admin_password:
            print("Admin Login Successfully......")
            self.admin_dashboard()
        else:
            ("Incorrect Username or Password...")

    def admin_dashboard(self):
        while True:
            print("\n ===================== Admin Dashboard =====================")
            print("1. Create New Bank Account")
            print("2. View All Accounts")
            print("3. Logout")

            choice = input("Enter Choice -")
            if choice == "1":
                self.create_account()
            elif choice == "2":
                if not self.accounts:
                    print("No Accounts found")
                else:
                    for acc in self.accounts.values():
                        print("-------------------------------------------------")
                        print(f"Account Number : {acc.account_number} || Holder Name : {acc.holder_name}")
                        print("-------------------------------------------------")
            elif choice == "3":
                print("Admin Logout Successfully........")
                break
            else:
                print("Invalid Choice")





    def costomer_login(self):
        account_number = input("Enter Account Number - ")
        pin = input("Enter PIN - ")

        account = self.accounts.get(account_number)
        if account and account.pin == pin:
            print(f"Welcome , {account.holder_name}")
            self.coustomer_dashboard(account)
        
        else:
            print("Invalid Account Number or PIN ")


        
    
    def coustomer_dashboard(self, account: Account):
        while True:
            print("\n========== Customer Deshboard ============")
            print("1. Deposit Money: ")
            print("2. Withdraw:")
            print("3. Check Balance: ")
            print("4. Logout....!")

            choice = input("Enter Choice - ")
            if choice == "1":
                amount = float(input("Enter Amount Diposit :"))
                account.deposit(amount)
            elif choice == "2":
                amount = float(input("Enter Amount to Withdraw:"))
                account.withdraw(amount)
            elif choice == "3":
                account.chack_balance()
            elif choice == "4":
                break
            else:
                print("Invalid Choice...!")






