# factorial program
# n = int(input("Enter any number: "))
# fact = 1
# for i in range(1, n + 1):
#     fact = fact * i
# print(fact)

# count digit in a program

# n = int(input("Enter any number: "))
# count = 0
# while n > 0:
#     n = n // 10
#     count = count + 1
# print("Total digits:", count)

# print the crossponding age 
# 0-12 :-child
# 13-19:-teenager
# 20-59:- adult
# 60 and above:- senior citizen

# age = int(input("Enter your age: "))
# if age >= 0 and age <= 12:
#     print("Child")
# elif age >= 13 and age <= 19:
#     print("Teenager")
# elif age >= 20 and age <= 59:
#     print("Adult")
# elif age >= 60:
#     print("Senior Citizen")
# else:
#     print("Invalid age")


# count occurance of all character within a string 
# input:-"apple"
# output:-a-1,p-2,l-1,e-1

# s = input("Enter a string: ")
# count = {}
# for ch in s:
#     if ch in count:
#         count[ch] = count[ch] + 1
#     else:
#         count[ch] = 1
# for ch in count:
#     print(ch, "-", count[ch])

# ===============or================
# n=input("Enter any string: ")
# dict1={}
# for i in n:
#     if i in dict1:
#         dict1[i]=dict1[i]+1
#     else:
#         dict1[i]=1    
# print(dict1)

# PATTERN

# A B C D E
# F G H I 
# J K L 
# M N
# O 
# range(start, stop, step)

# ch = 65
# for i in range(5, 0, -1):
#     for j in range(i):
#         print(chr(ch), end=" ")
#         ch += 1
#     print()

# prime no or not

# n = int(input("enter number: "))
# if n <= 1:
#     print("not a prime")
# else:
#     is_prime = True
#     for i in range(2, n // 2 + 1):
#         if n % i == 0:
#             is_prime = False
#             print(f"divisible by {i}")
#             break
    
#     if is_prime:
#         print("prime")
#     else:
#         print("not a prime")


# how many times blue in a list
# list1=['red','blue','green','blue','yellow']

# count = list1.count('blue')

# print("blue occurs", count, "times")

# =========or==========

# list1 = ['red', 'blue', 'green', 'blue', 'yellow']

# count = 0

# for i in list1:
#     if i == 'blue':
#         count = count + 1

# print("blue occurs", count, "times")

# find largest and smallest number in a list without using max(),min(),sort()

# list1=[8,2,15,1,9]
# largest = list1[0]
# smallest = list1[0]
# for i in list1:
#     if i > largest:
#         largest = i
#     if i < smallest:
#         smallest = i
# print("Largest number:", largest)
# print("Smallest number:", smallest)

# print the key of minimum value in a fllowing dictionary
# dict1={'mth':89,'phy':80,'chem':67,'eng':75}
# dict1 = {'mth': 89, 'phy': 80, 'chem': 67, 'eng': 75}

# keys = list(dict1.keys())
# print(keys)

# min_key = keys[0]
# print(min_key)
# min_value = dict1[min_key]
# print(min_value)

# for key in dict1:
#     if dict1[key] < min_value:
#         min_value = dict1[key]
#         min_key = key

# print("Minimum value key:", min_key)

# find common element in a two list

# list1 = [100, 20, 30, 40]
# list2 = [30, 40, 100, 60]

# common = []

# for i in list1:
#     if i in list2:
#         common.append(i)

# print(common)

# =========or==========
# list1 = [100, 20, 30, 40]
# list2 = [30, 40, 100, 60]

# common = []

# for i in list1:
#     for j in list2:
#         if i == j:
#             common.append(i)

# print(common)

# =======or=========
# list1 = [100, 20, 30, 40]
# list2 = [30, 40, 100, 60]

# common = set(list1).intersection(set(list2))

# print(common)

# ==============or================
# list1 = [100, 20, 30, 40]
# list2 = [30, 40, 100, 60]

# common = set(list1) & set(list2)

# print(common)

# remove duplicates in a list
#formula= sequence[start : stop : step]
d = [12, 23, 14, 25, 12, 26, 24, 23, 45]
print(d[:1])
n = len(d)
if n == 0 or n == 1:
    print(d)
else:
    j = 0
    for i in range(n):
        if d[i] not in d[:j]:
            d[j] = d[i]
            j = j + 1
    print("Array after removing duplicates:")
    for i in range(j):
        print(d[i], end=" ")

# ===========or============

# d = [12, 23, 14, 25, 12, 26, 24, 23, 45]

# n = len(d)

# if n == 0 or n == 1:
#     print(d)

# else:
#     j = 0

#     for i in range(n):
#         duplicate = False

#         for k in range(j):
#             if d[i] == d[k]:
#                 duplicate = True
#                 break

#         if duplicate == False:
#             d[j] = d[i]
#             j = j + 1

#     print("Array after removing duplicates:")

#     for i in range(j):
#         print(d[i], end=" ")
