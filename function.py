#1 Defin function
def add():
    a=10
    b=20
    print(a+b)

add()    
#2 Input, no return function
def add_tow_numbers(a,b):
    print(a+b)

add_tow_numbers(5,10)
add_tow_numbers(10,10)
#3 input, return function

def multiply(a,b):
    return a*b
result = multiply(12,2)
print(result)
#4 no input, return
def hello():
    return "Hello"
run = hello()
print(run)

def addition(a,b):
    result  = a+b
    return result
r = addition(10,22)
print(r)

def addition(*args):
    print(args)
    return sum(args)
r = addition(10,22,4,2,6)
print(r)

