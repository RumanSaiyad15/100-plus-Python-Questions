# Write a Python program to swap two variables
a = float(input("enter hight : "))
b = float(input("enter hight : "))
c = 0.5 * a * b
print("area of triangle is : ", c)


# Write a Python program to generate a random number.
import random
print(random.randint(1, 100))


# Write a Python program to convert kilometers to miles.
kilometers = float(input("Enter distance in kilometers: "))
miles = kilometers * 0.621371   
print(f"{kilometers} kilometers is equal to {miles} miles.")


# Write a Python program to convert Celsius to Fahrenheit.
# The formula to convert Celsius to Fahrenheit is: F = (C * 9/5) + 32
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius} degrees Celsius is equal to {fahrenheit} degrees Fahrenheit.")


# Write a Python program to display calendar.
import calendar
year = int(input("Enter year: "))
month = int(input("Enter month: "))
print(calendar.month(year, month))


# Write a Python program to solve quadratic equation.
import cmath
a = float(input("Enter coefficient a: "))
b = float(input("Enter coefficient b: "))
c = float(input("Enter coefficient c: "))
d = (b**2) - (4*a*c)
root1 = (-b + cmath.sqrt(d)) / (2*a)
root2 = (-b - cmath.sqrt(d)) / (2*a)
print(f"The roots are: {root1} and {root2}")

# Write a Python program to convert decimal to binary, octal and hexadecimal.
decimal = int(input("Enter a decimal number: "))
binary = bin(decimal)
octal = oct(decimal)
hexadecimal = hex(decimal)
print(f"Decimal: {decimal}")
print(f"Binary: {binary}")
print(f"Octal: {octal}")
print(f"Hexadecimal: {hexadecimal}")


# Write a Python Program to Check if a Number is Positive, Negative or Zero.
num = float(input("Enter a number: "))
if num > 0:
    print("The number is positive.")
elif num < 0:
    print("The number is negative.")
else:
    print("The number is zero.")


# Write a Python Program to Check Leap Year.
year = int(input("Enter a year: "))
if  (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")


# Write a Python Program to Check Prime Number.
""" Prime Numbers:
A prime number is a whole number that cannot be evenly divided by any other number
except for 1 and itself. For example, 2, 3, 5, 7, 11, and 13 are prime numbers because they
cannot be divided by any other positive integer except for 1 and their own value. """

num = int(input("Enter a number: "))
if num > 1:
    for i in range (2, int(num/2) + 1):
        if (num % i) == 0:
            print(f"{num} is not a prime number.")
            break
    else:
        print(f"{num} is a prime number.")
else:    print(f"{num} is not a prime number.")



# Write a Python Program to Print all Prime Numbers in an Interval of 1-10.
for num in range(1, 11):
    if num > 1:
        for i in range(2, int(num/2) + 1):
            if (num % i) == 0:
                break
        else:
            print(num)


# Write a Python Program to Find the Factorial of a Number.
num = int(input("Enter a number: "))
if num < 1 :
    print("Factorial is not defined for negative numbers.")
elif num == 0:
    print("The factorial of 0 is 1.")
else : 
    for i in range(1, num + 1):
        factorial = num*i
    print(f"The factorial of {num} is {factorial}.")
    

# Write a Python Program to Display the multiplication Table.
num = int(input("Enter a number: "))
print(f"Multiplication Table of {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")


# Write a Python Program to Print the Fibonacci sequence.
n = int(input("Enter the number of terms: "))
a, b = 0, 1
print("Fibonacci sequence:")
for i in range(n):
    print(a, end=' ') # end = " " isilye taki next num same line me print ho space ke sath
    a, b = b, a + b


# Write a Python Program to Check Armstrong Number?
"""  Armstrong Number : armstrong number is a number that is equal to the sum of its own digits raised to the power of the number of digits. For example, 153 is an armstrong number because 1^3 + 5^3 + 3^3 = 153. """
num = int(input("Enter a number: "))
order = len(str(num))
sum = 0
temp = num
while temp > 0:
    digit = temp % 100
    sum += digit ** order 
    temp //= 10
if num == sum:
    print(f"{num} is an Armstrong number.") 
else:    print(f"{num} is not an Armstrong number.")



# Write a Python Program to Find Armstrong Number in an Interval
lower = int(input("Enter lower range: "))
upper = int(input("Enter upper range: "))
print(f"Armstrong numbers between {lower} and {upper} are:")
for num in range(lower, upper + 1):
    order = len(str(num))
    sum = 0
    temp = num
    while temp > 0:
        digit = temp % 10 
        sum += digit ** order
        temp //= 10
    if num == sum:
        print(num)
    
# Write a Python Program to Find the Sum of Natural Numbers.

limit = int(input("enter limit : "))
sum = 0
for i in range (1, limit + 1 ):
    sum += i
print(f"The sum of natural numbers up to {limit} is {sum}.")

