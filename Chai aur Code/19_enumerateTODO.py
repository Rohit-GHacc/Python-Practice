list = ['apple', 'orange','banana','watermelon','grapes','papaya']

print(enumerate(list))
for key,value in enumerate(list, start = 1):
    print(key, value)

for value in list:
    print(value)