import os
import pathlib
# file = open('name.txt', 'r')
# content = file.read()
# # print(content)
# # file.close()

# with open('name.txt', 'r') as f:
#     contain = f.read()
#     print(contain)

# # with open('name.txt', 'w') as f:
# #     # f.write("hello world \n")    
# #     # f.write("good boy")
# #     f.write("ok")

# with open('name.txt', 'a') as f:
#     f.write("\n hello world \n")    
#     f.write("good boy\n")
#     f.write("ok")

# lines = ['\n I love python\n', 'I am new to python\n']
# with open('name.txt', 'a') as f:
#     f.writelines(lines)

if os.path.exists('oname.txt'):
    print("file exists")
else:
    print("file not found")

file_path = pathlib.Path('name.txt')

if file_path.exists():
    print('file exist')
    print(os.path.abspath('name.txt'))
    print(os.path.getsize('name.txt')) #bytes

with open('name.txt','r') as f:
    print(f.read(5))    

try:
    with open('name.txt','r') as f:
        print(f.read())    
    print(10/10)
    x = int('12')
    a = [1,2,3]
    print(a[1])
    x = 10
except ZeroDivisionError:
    print("Zero error")    
except FileNotFoundError:
    print("File not found")   
except ValueError:
    print("Invalid Value") 
except IndexError:
    print("Index error")   
except Exception as e:
    print("Some Error occurred!", e)
else:
    print("Code execited successfully!")        
finally:
    print("eta print hobe")    

#manually ekta exception trigger
def check_file(filename):
    if not filename.endswith('.txt'):
        raise ValueError("only .txt files are allowed")
    print("Valid File")

  

# Custom error handling
try:
    check_file('data.csv')
except Exception  as e:
    print(e)    