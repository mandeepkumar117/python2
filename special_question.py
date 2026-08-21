# Neon Number check karo
# Example:

# Number = 9
# Square = 9 × 9 = 81
# Digits ka sum = 8 + 1 = 9
# n=int(input("Enter a number: "))
# neon=n*n
# sum=0
# while neon>0:
#     last=neon%10
#     sum=sum+last
#     neon=neon//10
# if sum==n:
#     print("neon number")
# else:
#     print("not neon number")

# Niven Number / Harshad Number check karo
# Example: 18
# Digits ka sum = 1 + 8 = 9
# 18 % 9 = 0
# इसलिए 18 एक Harshad Number है

# n=int(input("Enter any number: "))
# original=n
# sum=0
# while n>0:
#     digit=n%10
#     sum=sum+digit
#     n=n//10
# if original%sum==0:
#     print("number is niven number")
# else:
#     print("not a niven number")


# Armstrong Number check karo

# n=int(input("Enter a number: "))
# length=0
# sum=0
# temp=n
# while n>0:
#     n=n//10
#     length+=1
# n=temp
# while n>0:
#     last=n%10
#     sum=sum+(last  ** length)
#     n=n//10
# if temp==sum:
#     print("number is armstrong number")
# else:
#     print("no is not armstong number")

#            or

# n = int(input("Enter a number: "))

# original = n
# temp = n
# count = len(str(n))

# sum = 0

# while temp > 0:
#     digit = temp % 10
#     sum = sum + (digit ** count)
#     temp = temp // 10

# if sum == original:
#     print(original, "is an Armstrong Number")
# else:
#     print(original, "is not an Armstrong Number")

# Palindrome Number check karo

# n=int(input("Enter any number: "))
# original=n
# sum=0
# while n>0:
#     last=n%10
#     sum=sum*10+last
#     n=n//10
# if original==sum:
#     print("number is palindron ")
# else:
#     print("nat apalindrom")

# Automorphic Number check karo
# Example: 25
# 25² = 625

# 625 ke last mein 25 hai, isliye 25 Automorphic Number hai

# n = int(input("Enter a number: "))

# square = n * n
# digits = len(str(n))

# if square % (10 ** digits) == n:
#     print(n, "is an Automorphic Number")
# else:
#     print(n, "is not an Automorphic Number")


# Spy Number check karo
# Example: 123
# Sum = 1 + 2 + 3 = 6
# Product = 1 × 2 × 3 = 6

# Isliye 123 Spy Number hai

# n=int(input("Enter any number: "))
# temp=n
# product=1
# sum=0
# while temp>0:
#     last=temp%10
#     sum=sum+last
#     product=product*last
#     temp=temp//10
# if sum==product:
#     print(n,"is a spy number")
# else:
#     print(n,"not a spy number")

# Duck Number check karo
# Example: 1023 → Duck Number ✅
# Example: 123 → Duck Number nahi hai

# n = int(input("Enter a number: "))

# temp = n
# found = False

# while temp > 0:
#     digit = temp % 10

#     if digit == 0:
#         found = True
#         break

#     temp = temp // 10

# if found:
#     print(n, "is a Duck Number")
# else:
#     print(n, "is not a Duck Number")

# Sunny Number check karo
# Example: 8
# 8 + 1 = 9
# 9 = 3 × 3

# Isliye 8 Sunny Number hai

# n = int(input("Enter a number: "))

# num = n + 1
# i = 1

# while i * i <= num:
#     if i * i == num:
#         print(n, "is a Sunny Number")
#         break
#     i += 1
# else:
#     print(n, "is not a Sunny Number")


# Perfect Number check karo
# Example: 6

# 6 ke proper divisors:
# 1, 2, 3
# Inka sum:
# 1 + 2 + 3 = 6
# Isliye 6 Perfect Number hai

n = int(input("Enter a number: "))

sum = 0

for i in range(1, n):
    if n % i == 0:
        sum = sum + i

if sum == n:
    print(n, "is a Perfect Number")
else:
    print(n, "is not a Perfect Number")