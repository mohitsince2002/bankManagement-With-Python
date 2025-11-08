class Account:
    def __init__(self, account_number,holder_name, pin, balance=0.0):
        self.account_number = account_number
        self.holder_name = holder_name
        self.pin = pin
        self.balance = balance



    def deposit(self, amount):
        if amount>0:
            self.balance += amount
            print(f"{amount} deposit successfully..!")
        else :
            print("Invalid Amount..!")

    def withdraw(self, amount):
        if 0 < amount < self.balance:
            self.balance -= amount
            print(f"{amount} Withdraw Successfully...")
        else:
            print("Insufficient Balance...!")

    def chack_balance(self):
        print(f"Current Balance : {self.balance}")








