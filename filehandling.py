# "r"	Read (default)
# "w"	Write (creates a new file or overwrites an existing one)
# "a"	Append (adds data to the end of the file)
# "x"	Create a new file (fails if it already exists)
# "b"	Binary mode (e.g., "rb", "wb")
# "t"	Text mode (default)
# "+"   open a disk file for updating(reading and writing)
# "r+"  we can read,write,(pointer start main hota hai).isme data delete nahi hota hai
# "w+"  we can read,write,(yadi data delete ho gaya to pointer starting main hota hai),data overwrite ho jata hai
# "a+"  we can read,append,(pointer end main rahta hai).isme data delete nahi hiota hai


# with open("filename.txt", "w") as file:
#     file.write("name: mandeep\n")
#     file.write("wish: happy birth day\n")
#     print(file.tell())

#     file = open("filename.txt", "x")

# ===========================

# f=open('n.txt', 'a+')
# print(f.tell())
# f.seek(0,0)
# print(f.tell())

# note:-

# seek("how many bits we moved", "from when")

# => 0 ->starting (by default)
# => 1 -> current position
# =>2 ->last position

# with open("student.txt", "r") as file:
#     print(file.tell())

#     print(file.read(5))

#     print(file.tell())

#     file.seek(0,5,15)

#     print(file.tell())

#     print(file.read())


# with open("n1.txt","ab+") as f:
#     print(f.tell()) # last position

#     f.seek(5)
#     print(f.tell())
#     f.seek(-5,2)
#     print(f.tell())

#     f.seek(2,1)
#     print(f.tell())
#     f.seek(-2,1)
#     print(f.tell())

# with open("n1.txt","r+") as f:
#     print(f.tell())
#     f.write("putho")
    # f.seek(11,1)
    # print(f.tell())
    # f.seek(9,1)
    # print(f.tell())

    # data=f.read(10)
    # print(data)
    # print(f.tell())


# with open("n2.txt","a+") as f:
#     x=f.read()
#     print(x)
#     print(f.tell())
    # f.seek(0)
    # data=f.read()
    # print(data)


# starting se

# 13 august Ko

# f = open("demo.txt", "r")

# print(f.tell())  # 0

# data = f.read(5)
# f.seek(3)
# print(data)
# print(f.tell())

# print(f.read(5))
# print(f.tell())

# f.seek(0)

# print(f.tell())
# print(f.read())

with open("demo.txt", "r") as f:

    print(f.tell())      # 0

    print(f.read(5))     # Hello

    print(f.tell())      # 5

    f.seek(3)   # cursor wapas 3 par chahe to aap 0 per bhi lekar ja sakte hai
    print(f.read(9))           

    print(f.tell())     

    print(f.read())      # Hello World