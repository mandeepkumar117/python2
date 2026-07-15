# *n=return tuple()
# **n=return dictionary{}


def stu(name,age=0,*n,school,city='bhopal',**y):
    print(name)
    print(age)
    print(n)
    print(school)
    print(city)
    print(y)

stu('neeraj',10,20,30,school='shss',city='reva',x=10,y=20)
# def xyz(**n):
#     print(n)
# xyz()    