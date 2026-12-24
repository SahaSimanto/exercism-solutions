def square(number):
    #pass
    if 0<number<=64:
        return 2**(number-1)
    else:
        raise ValueError("square must be between 1 and 64")


def total():
    #pass
    return ((2**64)-1)//(2-1)
