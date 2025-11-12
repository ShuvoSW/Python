a = {'shuvo': 12, 'joy': 14, 'likhon': 79, 1: [1,3,4,],2: [1,3,4,]}
print(type(a))
for i in a:
    print(i)
print("---------------------")
for i in a.values():
    print(i)    

print(a.keys(),a.values())

for k,v in a.items():
    print(f"Key Name: {k} , Values {v}")

a = [1,2,3]
b = ["Mango", "Banana", "Apple"]    
c = dict(zip(a,b))
print(dict(zip(a,b)))
print(c[1])