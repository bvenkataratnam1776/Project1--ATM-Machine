class Account:
    def __init__(self,acc_no,pin,balance):
        self.accno=acc_no
        self.__pin=pin
        self.__balance=balance
    def check_pin(self,pin):
        self.__pin==pin
    def deposit(self,amt):
        self.__balance+=amt
        print("amount credited successfully")
    def withdraw(self,amt):
        if amt<=self.__balance:
            self.__balance-=amt
            print("")
    def check_balance(self):
        return self.__balance
        
class atm:
    def __init__(self):
        self.accounts={}
        self.start()
    def create_acc(self):
        acc_no=input("enter your account number:")
        pin=int(input("enter your pin:"))
        balance=float(input("Enter your initial balance:"))
        self.accounts[acc_no]=Account(acc_no,pin,balance)
    def login(self):
        acc_no=input("enter your account number:")
        pin=int(input("enter your pin:"))
        account=self.accounts.get(acc_no)
        if account and account.check_pin:
            print("login successfully")
            return account
        else:
            print("enter valid details")
    def menu(self,account):
        while(True):
            print("\n1.Deposit\n2.Withdraw\n3.check balance\n4.Exit")
            choice=int(input("enter your choice:"))
            match(choice):
                case 1:
                    amount=float(input("enter amount to deposit"))
                    account.deposit(amount)
                case 2:
                    amount=float(input("enter amount to withdraw:"))
                    account.withdraw(amount)
                case 3:
                    print("your balance is:", account.check_balance())
                case 4:
                    break
                case __:
                    print("invalid choice")
    def start(self):
        self.create_acc()
        account=self.login()
        if account:
            self.menu(account)
ATM=atm()

