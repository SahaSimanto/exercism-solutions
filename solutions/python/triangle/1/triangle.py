"""Determine if a triangle is equilateral, isosceles, or scalene"""

def equilateral(sides):
    """Determine if a triangle is equilateral"""
    #pass
    a, b, c = sides

    if a <= 0 or b <= 0 or c <= 0:
        return False

    if a + b < c or b + c < a or a + c < b:
        return False

    return a == b == c

def isosceles(sides):
    """Determine if a triangle is isosceles"""
    #pass
    a, b, c = sides

    if a <= 0 or b <= 0 or c <= 0:
        return False

    if a + b < c or b + c < a or a + c < b:
        return False

    return a == b or a == c or b == c

def scalene(sides):
    """Determine if a triangle is scalene"""
    #pass
    a, b, c = sides

    if a <= 0 or b <= 0 or c <= 0:
        return False

    if a + b < c or b + c < a or a + c < b:
        return False

    return a != b and a != c and b != c