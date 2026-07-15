# with open("practice.txt","w") as f:
#     f.write("hi everyone \nwe are learning file i/o")
#     f.write("using java.\ni like programming in javataa")

# =====================================

# with open("practice.txt","r") as f:
#     data=f.read()
# new_data=data.replace("java","python")
# print(new_data)

# with open("practice.txt","w") as f:

#     f.write(new_data)

# =====================================
word="learning"
with open("practice.txt","r") as f:
    data=f.read()
    if(data.find(word) !=-1):
        print("found")
    else:
        print("not found")
