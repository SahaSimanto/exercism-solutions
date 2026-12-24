"""Module for identifying Armstrong numbers."""


def is_armstrong_number(number):
    #pass
    """Check whether a number is an Armstrong number."""

    if number < 0:
        return False

    digits = len(str(number))
    value = 0

    for digit in str(number):
        value += int(digit) ** digits

    return value == number