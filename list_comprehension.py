a = [3,4,5,6, 7,]
result = [i for i in a if i%2 == 0]
print(result)
b = [3,4,5,6, 7,]
new = [i**2 if i%2==0 else i for i in b]
print(new)