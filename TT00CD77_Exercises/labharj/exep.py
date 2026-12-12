def optionhandl(x):
    if not isinstance(x,int):
        raise ValueError("Input wasnt a number")
    elif x not in range(0,9):
        raise ValueError("Input wasnt in the range of options")
    return x