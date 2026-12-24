"""Functions for calculating grains of wheat on a chessboard."""


def square(number):
    """Calculate the number of grains on a given square."""
    #pass
    if 0<number<=64:
        return 2**(number-1)
    raise ValueError("square must be between 1 and 64")


def total():
    """Calculate the total number of grains on the chessboard."""
    #pass
    return ((2**64)-1)//(2-1)
