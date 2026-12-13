def optionhandl(x,y):
    if not isinstance(x,int):
        raise ValueError("Input wasnt a number")
    elif x not in range(1,y):
        raise ValueError("Input wasnt in the range of options")
    elif x == "" or x == None:
            raise ValueError("Input wasnt in the range of options")
    return x