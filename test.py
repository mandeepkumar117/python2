# complex example
# a = 3 + 4j
# print(a)
# print(type(a))
# 
# swaping
# a=10
# b=20
# a,b=b,a
# print(a,b)

# add element
# s = {1,2,3}
# s.add(4)
# print(s)

# union of two sets
# a = {1,2,3}
# b = {3,4,5}

# print(a | b)

# itersection of two sets
# a = {1,2,3}
# b = {3,4,5}

# print(a & b)

# check membership
# s = {10,20,30}
# print(20 in s)

# memoryview
# b = bytes([65,66,67])
# print(b)

# b = bytearray([1,2,3])
# b[0] = 100
# print(b)

# data = bytearray([10,20,30])
# mv = memoryview(data)

# print(mv[0])

# print(type(bytes([1,2])))
# print(bytes("Python","utf-8"))

# string

# text="hello python"
# print(text.replace("python", "world"))
# print(len(text))

# text="python programming"
# print(text.startswith("python"))



class a:
    __x=10
    def show(self):
        print("hello")
class b(a):
    pass
obj=b()
print(obj._a__x)