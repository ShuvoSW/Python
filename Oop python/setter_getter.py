class Employee:
    company_name = "Ostad Company"
    def __init__(self, name, salary):
        self.name =name
        self._salary =salary # by convention  /privet
    def get_salary(self, password):
        if password == "admin":
            print(self._salary)
        else:
            print("Invalid Access !")    
    def set_salary(self, password, salary):
        if password == "admin":
            self._salary = salary
            print(f"New salary: {self._salary}")
        else:
            print("Invalid Access !")    

ob1 = Employee("Shuvo", 30000)
ob2 = Employee("Joy", 50000)

ob1.get_salary("admin")
print(ob1._salary)
