# class A:
#     def m1(self):
#         print("m1 from A")

# class B(A):
#     def m1(self):
#         print("m1 from B")

# class C(A):
#     def m1(self):
#         print("m1 from C")

# class D(B, C):
#     def m1(self):
#         print("m1 from D")
# print(A.mro())
# print(B.mro())
# print(C.mro())
# print(D.mro())

# obj=D()
# obj.m1()


# ================or============

# class A:
#     def m1(self):
#         print("m1 from A")

# class B(A):
#     def m1(self):
#         print("m1 from B")
#         super().m1()

# class C(A):
#     def m1(self):
#         print("m1 from C")
#         super().m1()

# class D(B, C):
#     def m1(self):
#         print("m1 from D")
#         super().m1()

# obj = D()

# obj.m1()

# print(D.mro())

# =========or===========

# super() ka use kyon karte hai

class A:
    def newdisplay(self):
        print("From A")
class B(A):
    def display(self):
        print("From B")
        super().newdisplay()
obj = B()
obj.display()