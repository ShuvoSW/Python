# _init_(): Dunder method, Constructor
#Constructor 3 types
# 1 Default Constructor
# 2 Parameterized Constructor
# 3 Default Value Constructor
class Car:
    # def __init__(self):
    #     self.brand = ""
    #     self.model = ""
    def __init__(self, brand,model):
        self.brand = brand
        self.model = model
    def __init__(self, brand="Honda", model="Civic"):
        self.brand = brand
        self.model = model
    def display_info(self): #Instance Method
        print(f"Car brand: {self.brand} \n Car model: {self.model}")    

car1 = Car("Toyota","Corolla")
# car1.brand = "Toyota"
# car1.model = "Corolla"
# print(car1.brand)
# print(car1.model)

car2 = Car("Honda","Civic")
# car2.brand = "Honda"
# car2.model = "Civic"
# print(car2.brand, car2.model)

car1.display_info()
car2.display_info()

