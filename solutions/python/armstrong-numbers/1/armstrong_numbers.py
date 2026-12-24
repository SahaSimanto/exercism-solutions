"""Function to identify Armstrong Number"""

def is_armstrong_number(number):
    #pass
    if number < 0:
        return False

    digits = len(str(number))
    value = 0

    for i in str(number):
        value += int(i) ** digits

    return value == number