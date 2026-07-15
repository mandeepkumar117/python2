# lamda variable:expression

res=lambda x,y:x+y
print(res(4,5))

res=lambda x,y:print(x+y)
res(4,5)
# print(x)

res=lambda x,y:x+y
x=res(4,5)
print(x)

res=lambda x,y:print(x+y)
print(res(4,5))