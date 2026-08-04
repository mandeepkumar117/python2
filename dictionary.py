d = {
    "name": "Rahul",
    "age": 22
}

print(d)
print(d.get("name"))

print(d.keys())

print(d.values())

print(d.items())

d.update({"city": "Delhi"})
print(d)

print(d.pop("age"))

d.setdefault("age",26)
print(d)

# print(d.popitem())

# d2 = d.copy()
# print(d2)