def optionhandl(x, y):
    try:
        x = int(x) #we have to convert the input to an integer because it is a string by default
    except ValueError:
        raise ValueError("Your input wasnt a number")
    if x not in range(1, y):
        raise ValueError("Your input wasnt in the range of options")
    return x