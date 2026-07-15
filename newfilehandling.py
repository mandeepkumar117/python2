# f=open("student.txt",'r')
# data=f.read() # show all data of file
# print(data)
# print(type(data))
#Reading a file

# Q.) i want to see 5 character from starting
# data=f.read(20)
# print(data)

# Q.) i want to see first line
# line1=f.readline()
# print(line1)
# line2=f.readline()
# print(line2)
# line3=f.readline()
# print(line3)
# line4=f.readline()
# print(line4)

# writing a file
# f=open("student.txt","w") # or ek baat yado ye file exist nahi karti hai to wo nayi file bana deti hai
# f.write("I want to learn jabvaScrip with python") #overwrite on text which is delete the presenting text and add new text
# f=open("student.txt","a") # add the text at the end or iska bhi kaam same rahta hai yadi file exist nahi karti to wo nayi file bana denge
# f.write("\nAfter that node.js")
# f.close()


# f= open("demo.txt","r+")# jab hamen starting se overwrite karna ho to r+ ka use karte hai
# f.write("abc")
# print(f.read())
# f.close()

f= open("demo.txt","w+") # isse bhi text overwrite ho hata hai
print(f.read())
f.close()

