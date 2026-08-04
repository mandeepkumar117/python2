l = [30, 10, 20]
l.extend([40,60,70])
print(l)

l.append(100)
print(l)


# l.insert(1, 100)
# print(l)

# l.remove(100)
# print(l)

l.sort()
print(l)

l.reverse()
print(l)

print(l.count(20))
print(l.index(30))