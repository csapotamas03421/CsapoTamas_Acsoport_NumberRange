
def number_in_range_or_not(number):
    #within the range
    if number > 0 and number < 100:
        return "True"

    #outside the range -> under or above the range
    if number < 0 or number > 100:
        return "False"
    
    #on the range border -> on maximum or minimum border of the range
    if number == 0 or number == 100:
        return "True"
    
   