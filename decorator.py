# def outer_function(sanju):
#     def inner_function(x,y):
#         x=x+y
#         y=y+x
#         data=sanju(x,y)    
#         return data
#     return inner_function
# @outer_function
# def main_function(x,y):
#     z=x+y
#     return z
# result=main_function(5,3)
# print(result)

# def greet(fx):
#     def mfx(*args,**kwargs):
#         print("Good morning")
#         fx(*args,**kwargs)
#         print("Thanks for using this function")
#     return mfx
# # @greet
# def hello():
#     print("Hello world")
# # hello()
# result=greet(hello)
# result()

def outer_func(main_func):
    def inner_func(x,y):
        return x*y
    return inner_func
@outer_func
def main_func(p,q):
    return p+q
res=main_func(10,20)
print("mainmvalue",res)

@outer_func
def xyz(p,q):
    print("second value", p+q)
res=xyz(5,5)
print(res)