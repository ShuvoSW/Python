# # 1. single Inheritance

# class GrandFather:
#     def __init__(self, color, first_name):
#         self.color = color
#         self.first_name = first_name
#     def  gf_method(self):
#         print("I am from Grandfather")    

# class Father(GrandFather):
#     def __init__(self, hobby, color, first_name):
#         super().__init__(color, first_name)
#         self.hobby = hobby 
#     def  father_method(self):
#         print("I am from Father") 

# class Children(Father, GrandFather):
#     def __init__(self, fashion, hobby, color, first_name):
#         super().__init__('hobby', 'color', 'first_name')
#         self.fashion = fashion
#         self.color = color
#         self.first_name = first_name


# # gf1 = GrandFather("Blue", "Majumder")   
# # f1 = Father("Cricket","Blue", "Majumder")
# # print(f1.color)            
# c1 = Children("Test", "Badminton", "Blue", "Majumder")
# # c1.gf_method()
# # c1.father_method()
# print(c1.fashion, c1.color, c1.first_name)       


# Multiple inheritance

class GrandFather:
    def __init__(self, color, first_name):
        self.color = color
        self.first_name = first_name
    def  gf_method(self):
        print("I am from Grandfather")    

class Father(GrandFather):
    def __init__(self, hobby):
        self.hobby = hobby 
       
    def  father_method(self):
        print("I am from Father") 

class Children(Father, GrandFather):
    def __init__(self, fashion, hobby, color, first_name):
         GrandFather.__init__(self, color, first_name)
         Father.__init__(self, hobby)
         self.fashion = fashion 
   
        
c1 = Children("Test", "Badminton", "Blue", "Majumder")
c1.gf_method()
c1.father_method()
print(c1.fashion,c1.hobby, c1.color, c1.first_name)    