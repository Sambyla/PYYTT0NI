from comp import (greetings, options, info, mainhandlr)
from exep import (optionhandl)

greetings()

while True:
    options()
    
    try:
        startselec= int(input("Please type out your choice of action: "+"\n"))
        optionhandl(startselec)

    except ValueError as error:
        print(error)
        continue

    if startselec == 0:
        info()
    else:
        mainhandlr(startselec)

        


