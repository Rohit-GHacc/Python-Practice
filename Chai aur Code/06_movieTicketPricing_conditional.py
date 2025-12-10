# IF AGE >= 18 THEN TICKET PRICE = $12 ELSE PRICE = $8 AND DISCOUNT ON WEDNESDAYS = $2

age = int(input("Enter your age: "))
day = input("Enter day of the week: ")

price = 12 if age >=18 else 8
if day.lower() == "Wednesday".lower():
    price -= 2

print("Your ticket price is : ", price)