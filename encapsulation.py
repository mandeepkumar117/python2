# class Parent:
#     def __init__(self):
#         self._p=78
# class child(Parent):
#     def __init__(self):
#         Parent.__init__(self)
#         print ("We will call the protected member of base class: ", self._p)
#         self._p=433
#         print ("we will call the modified protected member outside the class: ",self._p)

# obj_1 = Parent()
# obj_2 = child() 
# print ("Access the protected member of obj_1: ", obj_1._p)
# print ("Access the protected member of obj_2: ", obj_2._p)   

# print(obj_1.__dict__)

# protected method

# protected variable------------ 
# class BankAccount: 
#     def __init__(self, account_number, balance): 
#         self.account_number = account_number  # Public attribute 
#         self._balance = balance               # Protected attribute 
 
#     def deposit(self, amount):
#         if amount > 0: 
#             self._balance += amount 
#             print(f"Deposited ${amount}. New balance: ${self._balance}") 
#         else: 
#             print("Invalid deposit amount!") 
 
#     def withdraw(self, amount):
#         if 0 < amount <= self._balance: 
#             self._balance -= amount   
#             print(f" Withdrew ${amount}. New balance: ${self._balance}") 
#         else: 
#             print("Invalid or insufficient funds!") 
 
#     def get_balance(self):  # Getter for _balance  
#         return self._balance 
 
# account = BankAccount("12345", 1000)
# print(f"Account Number: {account.account_number}")
# print(f"Balance (via getter): {account.get_balance()}") 
# print(f"Directly accessing balance: {account._balance}")
# account.deposit(500) 
# account.withdraw(300) 
 
# private variabale

# class BankAccount:
#     def __init__(self, account_number, balance):
#         self.__account_number = account_number
#         self.__balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"Deposited ${amount}. New balance: ${self.__balance}")
#         else:
#             print("Invalid deposit amount!")

#     def withdraw(self, amount):
#         if 0 < amount <= self.__balance:
#             self.__balance -= amount
#             print(f"Withdrew ${amount}. New balance: ${self.__balance}")
#         else:
#             print("Invalid or insufficient funds!")

#     def get_balance(self):
#         return self.__balance

# account = BankAccount("12345", 1000)

# print(account.__balance)   # ❌ Error
 
# =====sahi trika getter method se acces karna==============

# private variable------------ 
class BankAccount: 
    def __init__(self, account_number, balance): 
        self.__account_number = account_number  # Private attribute 
        self.__balance = balance                # Private attribute 
 
    def deposit(self, amount):
        if amount > 0: 
            self.__balance += amount  
            print(f"Deposited ${amount}. New balance: ${self.__balance}") 
        else: 
            print("Invalid deposit amount!") 
 
    def withdraw(self, amount):
        if 0 < amount <= self.__balance: 
            self.__balance -= amount 
            print(f"Withdrew ${amount}. New balance: ${self.__balance}") 
        else: 
            print("Invalid or insufficient funds!") 
 
    def get_balance(self):  # Getter for __balance 
         return self.__balance 
 
account = BankAccount("12345", 1000)
print(account._BankAccount__balance) 
print(account._BankAccount__account_number) 
print(account.deposit(10000))
print(account.withdraw(2000))

 

