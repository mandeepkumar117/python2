import pickle
import json

student={
    "name":"mandeep",
    "email":"mandeep@gmail.com",
    "contact":1234567890
}

data=pickle.dumps(student)
print(data)
print(type(data))

data1=pickle.loads(data)
print(data1)