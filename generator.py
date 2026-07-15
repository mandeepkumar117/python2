# def my_generator():
#     for i in range(1,100):
#         yield i
# gen=my_generator()
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))
# # print(next(gen))

# for i in gen:
#     print(i,end=" ")


# def even_numbers(limit):
#     for i in range(1,limit+1):
#         if i%2==0:
#             yield i
# n=eval(input("enter a number: "))
# for num in even_numbers(n):
#     print(num)


# def demo():
#     for i in range(1,10):
#         yield i
# x=demo()
# print(x)
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# print(next(x))
# for i in range(1,50):
#     try:
#         print(next(x))
#     except:
#         print("hello",end=" ")
#         break

# x = 1
# y = 0

# try:
#     z = x / y
#     print(z)
# except ZeroDivisionError:
#     print("You can't use 0 as the value of y.")

def demo():
    for i in range(1,100):
        yield i
x=demo()
print(x)
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
print(next(x))
for i in range(50):
    next(x)
    print(next(x))