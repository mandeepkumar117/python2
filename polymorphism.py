# class Duck:
#     def talk(self):
#         print("Quack..Quack")
        
# class Dog:
#     def talk(self):
#         print("Bow..Bow")
# class Cat:
#     def talk(self):
#         print("Moew..Moew")
# def my_func(obj):
#     obj.talk()

# duck=Duck()
# my_func(duck)
# cat=Cat()
# my_func(cat)
# dog=Dog()
# my_func(dog)

# 1)operator overlosding

# class Book:
#     def __init__(self, pages):
#         self.pages = pages

# obj1 = Book(100)
# obj2 = Book(200)

# print(type(obj1))
# print(type(obj2))
# print(type(obj1.pages))
# print(type(obj2.pages))

# print(obj1.pages + obj2.pages)

# print(obj1.pages.__add__(obj2.pages)) # this is not overloading

# class A:
#     def __init__(self,x):
#         self.x=x
#     def __add__(self, other):
#         print("hello")
#         print(self.x)
#         print(other.x)
#         return self.x+other.x
# class B:
#     def __init__(self,x):
#         self.x=x
#         print("hii")
#         print(self.x)
# a=A(10)
# b=B(20)
# print(a+b) # this is operator overloading

#method overloading
# 1)method overloading
#2)constructor overloading

# 1)method overloading
# class A:
#     def display(self):
#         print("Display fron class A")
#     def show(self):
#         print('Show from class A')
# class B(A):
#     def display1(self):
#         print("Display fron class B")
#     def show(self):
#         print('Show from class B') 

# c=B()
# c.display1()
# c.show()
# c.display()

# constructor overloading
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Employee(Person):
    def __init__(self,name,age,eno,esal):
        super().__init__(name,age)
        self.esal=esal
        self.eno=eno
    def display(self):
        print('Employee name: ',self.name)
        print('Employee Age: ',self.age)
        print('Employee number: ',self.eno)
        print('Employee salary: ',self.esal)

obj=Employee("mandeep",28,101,12000)
obj.display()
obj2=Employee('neeraj',26,102,14000)
obj2.display()