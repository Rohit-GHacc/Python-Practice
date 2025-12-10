for i in range(1,4):
    print(i)

li = ["apple", "banana", "cherry", 1,2,3]
for item in li:
    print(item)
else:
    print("done")

for i in range(5):
    pass

while i<5 and i>=0:
    print(i)
    i+=1

# functions
def greet(name):
    print(f"Hello, {name}")
greet("Rohit")

def avg():
    n1 = int(input("Enter first number: "))
    n2 = int(input("Enter second number: "))
    avg = (n1 + n2)/2
    print(avg)
avg()

print(dir(li))

# for i in range(5):
#     print(i) # prints numbers from 0 to 4 0,1,2,3,4

print(len(li))

import sys
print(sys.getrefcount(li))
print(sys.getrefcount(1))
print(sys.getrefcount(2))

repr('chai')