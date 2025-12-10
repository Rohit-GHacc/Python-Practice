class Employee:
    name = "Rohit"
    salary = 50000
    language = "Python"
    def showDetails(self):
        print(f"{self.name} earns {self.salary} and knows {self.language}") # *****************
    def __init__(self,name = "Rohit",salary=1200000,language="Python"):
        self.name = name
        self.salary = salary
        self.language = language

emp1 = Employee()
emp1.showDetails()
emp2 = Employee()
emp2.name = "Mansi"
emp2.showDetails()
emp3 = Employee("Ankit", 60000, "Java")
emp3.showDetails()

class Number:
    
    def __init__(self,n):
        self.n = n
x = Number(5)
y = Number(10)
print(x.n + y.n)