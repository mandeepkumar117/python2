#q ) check wether number is armstrong or not
# n = int(input("Enter number: "))

# sum = 0
# length = 0
# temp = n

# # Count digits
# while n > 0:
#     n = n // 10
#     length += 1

# # Restore original number
# n = temp

# # Calculate Armstrong sum
# while n > 0:
#     last = n % 10
#     sum = sum + (last ** length)
#     n = n // 10

# # Check Armstrong
# if temp == sum:
#     print(temp, "is an Armstrong number")
# else:
#     print(temp, "is not an Armstrong number")

# check wether number is prime or not
# n = int(input("Enter number: "))

# if n <= 1:
#     print("Not a Prime")
# else:
#     is_prime = True

#     for i in range(2, n // 2 + 1):
#         if n % i == 0:
#             is_prime = False
#             print(i)
#             break

#     if is_prime:
#         print("Prime")
#     else:
#         print("Not a Prime")

# reverse a string

# s=input("enter string :")
# print(s[::-1])

# find the largest number in list

# l=[12,43,56,67,100,34,24]
# largest=l[0]
# for i in l:
#     if i>largest:
#         largest=i
#         print(i)
# print("largest number: ",largest)

# l=[12,43,56,67,100,34,24]
# s=sorted(l)
# print(s)
# print(s[-1])

# count vowel in a string
# vowel = ['a', 'A', 'e', 'E', 'i', 'I', 'o', 'O', 'u', 'U']

# mystr = input("Enter a string: ")
# count = 0
# for ch in mystr:
#     if ch in vowel:
#         count=count+1
#         print(ch)
# print("Total vowels:", count) 


# Write a program to print Harmonic Series of n terms where n is input by user :
#  1/1+1/2+1/3+1/4+1/5.....

# n=int(input("Enter a number: "))
# sum=0
# for i in range(1,n+1):
#     if i<n:
#         print(f"(1/{i})+",end="")
#     else:
#         print(f"(1/{i})=",end="")
#     sum += 1.0 / i 
# print(f"({sum:.2f})")     
# 


# Write a program to print Fibonacci series of n terms where n is input by user :
# 0 1 1 2 3 5 8 13 24 .....

# n1=0
# n2=1
# n3=0
# n = int(input("Enter number of terms: "))
# print(n1, n2, end=" ")
# for i in range(1,n-1):
#     n3=n1+n2
#     print(n3, end=" ")
#     n1=n2
#     n2=n3

# find the sum of a digits a number

# n = int(input("Enter a number: "))
# sum = 0

# while n > 0:
#     digit = n % 10
#     sum = sum + digit
#     n = n // 10

# print("Sum of digits =", sum)

#check wether a string is palindrom or not

# s=input("Enter a string: ")
# p=s[::-1]
# if p==s:
#     print("string is palindron",end=" ")
# else:
#     print("string is not palindrom")    


# sort a program

# nums = [50, 20, 40, 10, 30]

# n = len(nums) 

# for i in range(0, n):
#     for j in range(i + 1, n):
#         if nums[i] > nums[j]:
#             temp = nums[i]
#             nums[i] = nums[j]
#             nums[j] = temp

# print(nums)

#merge two dictionaries

# dict1={"a":1,"b":2}
# dict2={"c":3,"d":5}
# dict1.update(dict2)
# print(dict1)

# count the frequency of each characyer in a string

# n=input("Enter any string: ")
# dict1={}
# for i in n:
#     if i in dict1:
#         dict1[i]=dict1[i]+1
#     else:
#         dict1[i]=1    
# print(dict1)      
# 

# find the second highest element in a list

# l = [45, 80, 30, 70, 20]
# if l[0] > l[1]:
#     high=l[0]
#     shigh=l[1]
# else:
#     high=l[1]
#     shigh=l[0]
# for i in range(2,len(l)):
#     if l[i] > high:
#         shigh=high
#         high=l[i]
#     elif l[i] > shigh:
#         shigh=l[i]
# print("second highest element in a list: ",shigh )     
# 
# remove duplicates in a list

# d=[12,23,14,25,12,26,24,23,45]
# # newl=[]
# n=len(d)
# if n==0 or n==1:
#     print(d)
# else:
#     j=0
#     for i in range(n-1):
#         if d[i]  != d[i+1]:
#             d[j]=d[i]
#             j=j+1
#     d[j]=d[n-1]
#     j=j+1

#     print("Array after removing duplicates:")
#     for i in range(j):
#         print(d[i], end=" ")
