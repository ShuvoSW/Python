# def my_func(f_name,l_name,age):
#     print(f"My name is {f_name} {l_name}. I am {age} years old")
# my_func(l_name="majumder",f_name="Shuvo",age=23)    

def my_func(**kwargs):
    print(kwargs)
    print(f"My name is {kwargs['f_name']} {kwargs['l_name']}. I am {kwargs['age']} years old")
my_func(l_name="majumder",f_name="Shuvo",age=23,address="Comilla")    