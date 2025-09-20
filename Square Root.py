
import math
try:
    number = float(input("Enter a number to find its square root: "))
    if number < 0:
        print("Cannot calculate the square root of a negative number.")
    else:
        result = math.sqrt(number)
        print(f"The square root of {number} is {result}")
except ValueError:
    print("You input is wrong.Please try again plz")