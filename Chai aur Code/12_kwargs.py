def print_kwargs(**kwargs):
    print(kwargs)
    print(*kwargs)
    # print(**kwargs)
    for key,value in kwargs.items():
        print(f"{key} : {value}")

print_kwargs(name="Rohit", power = "Brain",enemy = "Distraction")


# KEYWORD ARGUMENTS