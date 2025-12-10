f = open('file.txt')
data = f.read()
print(data)
f.close()

f = open('file.txt','a')
f.write('\nHave a nice day!')
f.close()

f = open('file.txt')
print(f.readline())
f.close()

with open("file.txt", "a") as f:
    f.write("Hello")