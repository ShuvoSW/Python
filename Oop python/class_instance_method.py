class Employee:
    company_name = "Ostad Company"
    def __init__(self, name, salary):
        self.name =name
        self.salary =salary
    def display_info(self):
        print(f"EMP Name: {self.name}\nSalary: {self.salary}")    
    @classmethod
    def change_company_name(cls, name):
        cls.company_name = name

ob1 = Employee("Shuvo", 30000)
ob2 = Employee("joy", 40000)
ob1.display_info()  
ob2.display_info()  
Employee.change_company_name("ABC Company")   
print(ob1.company_name)   
print(ob2.company_name)   