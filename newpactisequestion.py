# Example 1: Write a program to check given no is positive. (Only if-statement)  
# n=eval(input("enter a number: "))
# if n>0:
#     print("numbeer is positive")

# Example 2: Write a program to check given no is positive or negative. (Only if-else statement) 
# n=eval(input("enter a number: "))
# if n>0:
#     print("numbeer is positive")
# else:
#     print("number is negative")

# Example 3: Write a program to check given no is positive, negative or Zero.(Only ifelif-else statement) 

# n=eval(input("enter a number: "))
# if n>0:
#     print("numbeer is positive")
# elif n==0:
#     print("number is zero")
# else:
#     print("number is negative")

# Example 4: Write a program to swap two variables without using third variable. 
# a=10
# b=20
# print("pahle me a= ",a,"b=",b)
# a,b=b,a
# print("baad me a= ",a,"b=",b)

# Example 5: Write a program to swap two variables using third variable. 

# a=10
# b=20
# print("pahle me a= ",a,"b=",b)
# temp=a
# a=b
# b=temp
# print("baad me a= ",a,"b=",b)

# Example 6: Write a program to swap two variables using using Addition and Subtraction.  
# a=5
# b=30
# print("pahle me a= ",a,"b=",b)
# a=a+b 
# b=a-b 
# a=a-b 
# print("baad me a= ",a,"b=",b)

# Example 9:  Write a program to find squre root of given no. 

# num=255
# sqrt=num ** 0.5
# print("square root of ", num,"is",sqrt)

# =============== or===============

# import math

# num=float(input("enter any number"))

# sq=math.sqrt(num)
# print("square root of ", num,"is",sq)

# Example 10: Write a program to find largest no among the three inputs numbers. 

# n1=int(input("Enter first number: "))
# n2=int(input("Enter second number: "))
# n3=int(input("Enter third number: "))

# if n1>=n2 and n1>=n3:
#     largest=n1
# elif n2>=n1 and n2>=n3:
#     largest=n2
# else:
#     largest=n3
# print("largest number is: ",largest)

# Example 11: Write a program to find area of  triangle. (1/2* hight*base) 

# base=int(input("Enter a base: "))
# hieght=int(input("Enter a height: "))

# area=1/2 * base * hieght
# print(area)

# Example 12: Write a program to find area of square. 

# base=int(input("Enter a base: "))

# area=base * base
# print("area of square is : ",area)

# Example 13: Write a program to find given year is leep year or not. 
# num=int(input("enter year: "))
# if num%100!=0 and num%4==0:
#     print(num, "is a leap year")
    
# elif num % 400==0 and num % 100==0:
#     print(num,"is a leap year")        
# else:
#     print(num,"is not aleap year")



# ========While-Loop EXAMPLES =======

# Example 1: Write a program to display n natural numbers. (In Horizontal-
# 1,2,3,4,5…….. ) 

# n=int(input("Enter a number: "))
# i=1
# while i<=n:
#     print(i," ",end="")
#     i=i+1

# Example 2: Write a program to calculate the sum of numbers. 

# n=int(input("Enter any number: "))
# sum=0
# i=1
# while i<=n:
#     sum=sum+i
#     i=i+1
# print("total sum of numbers is: ",sum)


# Example 3: Write a program to find even no. (2,4,6,8,….) 

# n=int(input("Enter a number: "))
# i=1
# while i<=n:
#     if i%2==0:
#         print(i," ",end=" ")
#     i=i+1

# Example 4: Write a program find odd no.(1,3,5,7,9,……) 
# n=int(input("Enter any number: "))
# i=1
# while i<=n:
#     if i%2!=0:
#         print(i," ",end=" ")
#     i=i+1

# Example 5: Write a program to find factorial of given no. 
# n=int(input("Enter any number: "))
# if n<0:
#     print("not define factorial number")
# fact=1
# i=1
# while i<=n:
#     print(i," ",end=" ")
#     fact=fact*i
#     if i!=n:
#         print("*")
#     i=i+1
# print("factorial of",n,"=",fact)

# Example 6: Write a program to print your names ten times.       

# name=int(input("Enter any string: "))
# i=1
# while i<=name:
#     print("mandeep"," ",end="")
#     i=i+1

# Example 7: Write a program to find how many vowels and consonants are present in strings. 
# mystr=input("Enter any string: ")

# mylist=['A','E','I','O','U','a','e','i','o','u']
# vowels=0
# consonant=0
# i=0
# while i<len(mystr):
#     ch=mystr[i]
#     if ch >='a' and ch<='z':
#         if ch in 'aeiou':
#             vowels+=1
#         else:
#             consonant+=1
#     i=i+1
# print("vowels is:",vowels)
# print("consonat is:",consonant)

# Example 8: Write a program to add 5 in each elements in given list.  
# [10,20,30,40,50] 

# n=int(input("Enter a number: "))
# i=0
# lst=[]
# while i<n:
#     num=int(input("enter a list number: "))
#     lst.append(num)
#     i=i+1
# i=0
# while i<n:
#     lst[i]=lst[i]+5
#     i=i+1
# print("new list after adding 5: ",lst)

# Example 9: Write a program to add 5 in each elements in given tuple. (10,20,30,40,50) 

# n=int(input("Enter a number: "))
# i=0
# lst=[]
# while i<n:
#     num=int(input("enter a list number: "))
#     lst.append(num)
#     i=i+1
# i=0
# while i<n:
#     lst[i]=lst[i]+5
#     i=i+1
# print("new list after adding 5: ",tuple(lst))

# Example 10: Write a program to create a list from given string.  

# mystr=input("Enter a string: ")
# lst=[]
# i=0
# while i<len(mystr):
#     lst.append(mystr[i])
#     i=i+1
# print("after creating alist",lst)


# =======Examples for FOR_LOOPs=========== 


# Example 1: Print the first 10 natural numbers using for loop. 
# Example 2: Python program to print all the even numbers within the given range. 
# Example 3: Python program to calculate the sum of all numbers from 1 to a given number. 
# Example 4: Python program to calculate the sum of all the odd numbers within the given range. 
# Example 5: Python program to print a multiplication table of a given number Example

# n=int(input("Enter a table number: "))
# for i in range(1,10+1):
#     print(n," ","*",i,"=",n*i)

# Example 6: Python program to display numbers from a list using a for loop. 

# n=int(input("Enter a number: "))
# lst=[]
# i=0
# while i<n:
#     num=int(input("Enter a list element: "))
#     lst.append(num)
#     i=i+1
# print("before list: ",lst)

# for i in lst:
#     print(lst)


# Example 7: Python program to count the total number of digits in a number. 

# n=int(input("Enter a number: "))
# count=0
# for i in str(n):
#     count=count+1
# print(count)

# Example 8:  .(madam=madam) 

# mstr=input("enter a string: ")
# rev=mstr[::-1]
# print(rev)

# Example 9: Python program that accepts a word from the user and reverses it. 
# Example 10: Python program to check if a given number is an Armstrong number. (153=1**3+5**3+3**3) 

# n=int(input("Enter any number: "))
# sum=0
# length=0
# temp=n
# while n>0:
#     n=n//10
#     length+=1
# n=temp
# while n>0:
#     last=n%10
#     sum=sum+(last ** length)
#     n=n//10
# if temp==sum:
#     print("number is armstrong number")
# else:
#     print("no is not armstong number")

# Example 12: Python program to get the Fibonacci series. (0,1,1,2,3,5,8,13,21……………..) 

# n1=0
# n2=1
# n3=0
# n=int(input("Enter a number: "))
# print(n1,n2,end=" ")
# for i in range(1,n-1):
#     n3=n1+n2
#     print(n3,end=" ")
#     n1=n2
#     n2=n3

# Example 14: Python program to find the factorial of a given number. 

# n=int(input("Enter any number: "))
# if n<0:
#     print("not define factorial number")
# fact=1
# for i in range(1,n+1):
#     print(i," ",end=" ")
#     fact=fact*i
#     if i!=n:
#         print("*")
# print("factorial of",n,"=",fact)


# Example 15: Python program that accepts a string and calculates the number of digits and letters. 
# Example 16: Write a Python program that iterates the integers from 1 to 25. 
# Example 17: Python program to check the validity of password input by users. 
# Example 18: Python program to convert the month name to a number of days. 


#Exaple 19: second highest element

# l=[22,34,56,98,45,78,87]
# if l[0]> l[1]:
#     high=l[0]
#     shigh=l[1]
# else:
#     high=l[1]
#     shigh=l[0]

# for i in range(2,len(l)):
#     if l[i]>high:
#         shigh=high
#         high=l[i]
#     else:
#         shigh=l[i]
# print("second highest number id: ",shigh)


# Example 20: count frequency

mystr=input("Enter a string: ")
dict1={}
for i in mystr:
    if i in dict1:
        dict1[i]=dict1[i]+1
    else:
        dict1[i]=1
print(dict1)