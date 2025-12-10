def F():
    x = 20
    def closure():
        print(x)
    return closure

func = F()
func()

print(func.__closure__)
#  X KI VALUE YAAD RHI F KO


def chai_coder(num):
    def actual(x):
        return x ** num
    return actual
x = chai_coder(2)
y = chai_coder(3)

print(x(3))
print(y(3))