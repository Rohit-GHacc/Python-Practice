n = int(input("Enter a number : "))
sum = 0
if (n%2) ==0 :
    sum = (2 + n) * (n/4) if n > 2 else 2
else:
    sum = (2 + n - 1) * ((n-1)/4) 
# it works in python but won't work in C++/JAVA @ROHIT

print(f"Using mathematical logic, sum of evens upto {n}: ",sum)
sum = 0
# for i in range(10):
#     print(i)
for i in range(n+1):
    if i%2 == 0:
        sum += i 
print("Using loop")
print( "Sum of even numbers is : ", sum)