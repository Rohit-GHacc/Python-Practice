def decor(func): # here func is add function
    def wrapper(*args, **kwargs):
        print("Before original function")
        result = func(*args, **kwargs)
        print("After original function")
        return result
    return wrapper

@decor
def add(a,b):
    return a + b

print(add(5,6))

class Student:
    def __init__(self, name):
        self.name = name
        
    @staticmethod # in-built decorator
    def displayName():
        print("displaying Name")

Student.displayName()