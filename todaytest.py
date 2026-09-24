# list1=[20,4,9,11,7]
# high=0
# shigh=0
# if list1[0]>list1[1]:
#     high=list1[0]
#     shigh=list1[1]
# else:
#     high=list1[1]
#     shigh=list1[0]
# for i in range(2,len(list1)):
#     if list1[i]>high:
#         shigh=high
#         high=list1[i]
#     elif list1[i]>shigh:
#         shigh=list1[i]
# print("and second highest value is: ",shigh)

n=int(input("Enter any number: "))
sum=0
length=0
temp=n
while n>0:
    n=n//10
    length +=1
n=temp
while n>0:
    last=n%10
    sum=sum+(last**length)
    n=n//10
if sum==temp:
    print("armstrong number")
else:
    print("not a armstrong number")


# mylist=[10,2,9,4,5]
# newlist=[]
# for i in mylist:
#     # newlist[i]=newlist[i]+5
#     newlist.append(i+5)
# print(newlist)
