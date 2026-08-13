# class variable
# class Student:

#     school="ABC"  # class variable

#     def __init__(self):
#         self.school="XYZ"

# s=Student()

# print(Student.school)
# print(s.school)

# instance variable
# class Student:

#     def __init__(self, name, age):
#         self.name = name  #instance variable
#         self.age = age   #instance variable


# class Student:

#     def __init__(self):
#         self.name="Rahul"
#         self.age=20

# s=Student()

# print(s.__dict__)

# class Student:

#     def __init__(self):
#         self.name = "Rahul"      # Instance Variable

#     def display(self):
#         age = 20                 # Local Variable

#         print(self.name)
#         print(age)

# s = Student()

# s.display()

# stsatic variable

# class Demo:

#     def __init__(self):
#         print("This is constructor")
#         Demo.a = 20      # Static Variable declare

#     def m(self):
#         print("This is method")
#         print(Demo.a)
#         print(obj.a)

# print(Demo.__dict__)    # Class Dictionary

# obj = Demo()

# print(Demo.a)
# print(obj.a)

# obj.m()



# Declaring Static Variable Inside Class Method

# class Demo:

#     @classmethod
#     def m(cls):
#         Demo.a = 20      # Static Variable

#         print("This is class method")
#         print(Demo.a)
#         print(obj.a)

# obj = Demo()

# obj.m()
# print("end method")
# print(obj.a)
# print(Demo.a)

# =========or=======

# class Demo:

#     @classmethod
#     def m(cls):
#         cls.a = 20      # Static Variable

#         print("This is class method")
#         print(cls.a)
#         print(obj.a)

# obj = Demo()

# obj.m()

# print(obj.a)
# print(Demo.a)      # ✅ Correct

# ========or========

# class Demo:

#     @classmethod
#     def m(cls):
#         cls.a = 20      # Static Variable

#         print("This is class-method")
#         print(Demo.a)
#         print(obj.a)

# obj = Demo()

# obj.m()

# print(obj.a)
# print(Demo.a)

# Declaring static varable inside static method

class Demo:
    @staticmethod
    def m():
        Demo.a=20
        print("this is demo class")
        print(Demo.a)
        print(obj.a)
obj=Demo()
obj.m()
print(Demo.__dict__)
print(obj.a)
print(Demo.a)

# Declaring static varable inside class method
# class Demo:

#     @classmethod
#     def m(cls):
#         Demo.a = 20      # Static Variable

#         print("This is class-method")
#         print(Demo.a)
#         print(obj.a)

# obj = Demo()

# obj.m()

# print(obj.a)
# print(Demo.a)

# ==========or================

# class Demo:

#     @classmethod
#     def m(cls):
#         cls.a = 20      # Static Variable

#         print("This is class-method")
#         print(Demo.a)
#         print(obj.a)

# obj = Demo()

# obj.m()

# print(obj.a)
# print(Demo.a)


# Instance methods

# class Demo:
#     def __init__(self,a):
#         self.a=a
#     def m(self):
#         print(self.a)
# d=Demo(10)
# d.m()

# class methods

# class Test:
#     x = 200          # Class Variable

#     @classmethod
#     def get_radius(cls):
#         return cls.x

# obj = Test()

# print("Access by class name")
# print(Test.get_radius())

# print("Access by object")
# print(obj.get_radius())