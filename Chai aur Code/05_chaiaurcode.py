print(repr('chai'))
print(str('chai'))
print('chai')
# run above code in terminal to see the diffrence between repr and str

import math
print(math.ceil(5.3)) # **
print(math.floor(-5.5)) # **
# print(math.trunc(5.9)) # **
# print(math.sqrt(16)) # **
# print(math.pow(2,3)) # **
# print(math.factorial(5))
# print(math.gcd(12,15))
# print(math.lcm(12,15))
# print(math.sin(math.pi/2))
# print(math.cos(0))
# print(math.tan(math.pi/4))
# print(math.log(100,10))
# print(math.exp(2))
# print(math.radians(180))
# print(math.degrees(math.pi))

import random
l1 = ['lemon', 'masala', 'ginger', 'mint']
print(random.choice(l1))
print(random.randint(1,100))
random.shuffle(l1)
print(l1)

from decimal import Decimal
a = Decimal('0.1')
b = a + a + a - (3 * a)
print(b)
print(5 * a)

from fractions import Fraction
f1 = Fraction(1,3)
f2 = Fraction(2,5)
print(f1 + f2)
print(f1 * f2)


setone = {1,2,3,4,5}
settwo = {4,5,6,7,8}
print(setone | settwo) # or print(setone.union(settwo))
print(setone & settwo) # or print(setone.intersection(settwo))
print(setone - settwo) # or print(setone.difference(settwo))
print(setone ^ settwo) # or print(setone.symmetric_difference(settwo))

chai = "  Masala Chai  "
print(chai.upper())
print(chai.strip())
print(chai.replace("Chai", "Tea"))
print(chai.strip().split(" "))
print(chai.count('a'))
print(chai.find('Chai'))
