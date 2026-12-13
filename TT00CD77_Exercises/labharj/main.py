from comp import (greetings, options, info, mainhandlr)
from exep import (optionhandl)

greetings()

while True:
    options()
    
    try:
        startselec= input("Please type out your choice of action: ")
        print("\n")
        optionhandl(startselec, 4)# 4 but since it starts at 0, it represents the amount of options the user allowed to have
        startselec = int(startselec)

    except ValueError as error:
        # print("Something went wrong with your input. Please try again.\n")
        print(error)
        continue

    if startselec == 1:
        info()
    else:
        mainhandlr(startselec)

        


