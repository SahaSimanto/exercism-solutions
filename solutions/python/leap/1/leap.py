"""Determine whether a given year is a leap year"""

def leap_year(year):
    #pass
    """Function takes in year and determines if it was leap year or not"""
    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)
