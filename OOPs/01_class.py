# class Car:
#     brand = None
#     model = None

# myCar = Car()
# print(myCar)

class Car:
    def __init__(self, brand, model):
        self.__brand = brand
        self.__model = model
    def fullName(self):
        print(f"{self.__brand} {self.__model}")
    def getBrand(self):
        return self.__brand
    def getModel(self):
        return self.__model
    @property
    def model(self):
        return self.__model

myCar = Car("Mahindra", "XUV700")
print(myCar.getBrand(), myCar.getModel())
# myCar.x = "y"
# print(myCar)
# myCar.model = "Defender" #  AttributeError: property 'model' of 'Car' object has no setter
print(myCar.getBrand(), myCar.getModel())

# INHERITANCE

class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size
myNewCar = ElectricCar("Tesla","Model S","85kWh")
myNewCar.fullName()

# kisi bhi variable in a class ka naam __ se start karne se wo private bn jata hai - yahi hai encapsulation



