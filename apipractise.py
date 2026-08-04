import pickle

student={
    "name":"mandeep",
    "email":"mandeep@gmail.com",
    "contact":1234567890
}
with open('student.dat','ab') as file:
    pickle.dump(student,file)


with open('student.dat','rb') as file:
    data=pickle.load(file)
    print(data)