#what is encapsulation?=
#a=12=>public
#__a=> private
#_a=> protected

#=>wrap code and data together as single unit and
# protect it from outside of world

class Account:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance
    def deposit(self, amount):
        self.__balance += amount
        print("amount deposited=", amount)
    def withdraw(self,amount):
        if amount <= self.__balance:
            self.__balance-= amount
            print("withdraw successfull")
    def show_balance(self):
        print("account holder name=", self.name)
        print("main account number balance=", self.__balance)


a=Account(name="tops", balance=20000)
a.deposit(300)
a.__balance = 3000
a.show_balance()
a.name="shefali"
a.withdraw(500)
a.show_balance()
