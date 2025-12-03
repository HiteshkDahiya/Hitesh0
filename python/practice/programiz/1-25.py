# 01--Python Program to Print Hello world!
# print("Hello world!")

# 02--Python Program to Add Two Numbers
# num1 = float(input("Enter a Number:"))
# num2 = float(input("Enter a Number:"))
# sum = num1 + num2
# print("Sum of {0} and {1} is {2}".format(num1,num2,sum))

# 03--Python Program to Find the Square Root
# num=float(input("Enter a NUmber:"))
# sr = num ** 0.5
# print('Square Root of %0.3f is %0.3f'%(num,sr))

# 04--Python Program to Calculate the Area of a Triangle
# a=int(input('Enter first side of triangle:'))
# b=int(input('Enter second side of triangle:'))
# c=int(input('Enter third side of triangle:'))
# s = (a+b+c)/2
# area = (s*(s-a)*(s-b)*(s-c)) ** 0.5
# print('area of triangle with sides {0},{1},{2} is {3}'.format(a,b,c,area))

# 05--Python Program to Solve Quadratic Equation
# quadratic Equation is ax*2 + b*x + c
# a = int(input('Enter value of a:'))
# b = int(input('Enter value of b:'))
# c = int(input('Enter value of c:'))
# if a == 0:
#     print("value of 'a' can't be zero.")
# else:
#     sol1 = (-b + (b**2-4*a*c)**0.5)/2*a
#     sol2 = (-b - (b**2-4*a*c)**0.5)/2*a
#     print("solution of quadratic equation with value {0},{1},{2} is {3} and {4}.".format(a,b,c,sol1,sol2))

# 06--Python Program to Swap Two Variables
# x = 5
# y = 6
# using temp
# temp = x
# x = y
# y = temp
# print(x, y)
# using swap
# x, y = y, x
# print(x, y)
# using arithmetic
# x = x + y
# y = x - y
# x = x - y
# print(x, y)

# 07--Python Program to Generate a Random Number
# import random
# r = random.randint(0,9)
# print(r)

# 08--Python Program to Convert Kilometers to Miles
# conv_fec = .621371
# km =float(input('Enter kilometers:'))
# miles = km * 0.621371
# print('{0}km in miles = {1}miles'.format(km,miles))

# 09--Python Program to Convert Celsius To Fahrenheit
# cels = float(input('Enter value of temperature degree in Celsius: '))
# fahr = (cels*1.8) + 32
# print('{0} degree celsius in fahrenheit is: {1} degree fahrenheit'.format(cels,fahr))

# 10--Python Program to Check if a Number is Positive, Negative or 0
# num = int(input('Enter a Number:'))
# if num > 0:
#     print("given number is Positive.")
# if num == 0:
#     print("given number is Zero.")
# if num < 0:
#     print("given number is Negative.")

# 11--Python Program to Check if a Number is Odd or Even
# num = int(input('Enter a number: '))
# if num%2 == 0:
#     print("number is even.")
# else:
#     print('number is odd.')

# 12--Python Program to Check Leap Year
# year = int(input("Enter a year:"))
# if year%400 == 0 or (year%4 == 0 and year%100 != 0):
#     print('year is a leap year')
# else:
#     print("year is not a leap year")

# 13--Python Program to Find the Largest Among Three Numbers
# num1 = int(input("Enter a number: "))
# num2 = int(input("Enter a number: "))
# num3 = int(input("Enter a number: "))
#
# if num1 > num2 and num1 > num3:
#     print('{0} is largest number.'.format(num1))
# elif num2 > num1 and num2 > num3:
#     print('{0} is largest number.'.format(num2))
# elif num3 > num1 and num3 > num1:
#     print('{0} is largest number.'.format(num3))

# 14--Python Program to Check Prime Number
# num = int(input('Enter a number: '))
# flag = True
# if num == 0 or num == 1:
#     flag = False
# elif num > 1:
#     for i in range(2,num):
#         if num%i == 0:
#             flag = False
#             break
# if flag:
#     print("number is a prime number.")
# else:
#     print("number is not a prime number.")

# 15--Python Program to Print all Prime Numbers in an Interval
# st = int(input("Enter a number that start the interval: "))
# end = int(input("Enter a number that end the interval: "))
# for num in range(st, end + 1):
#     if num > 1:
#         for i in range(2, num):
#             if num%i == 0:
#                 break
#         else:
#             print(num)


# 16--Python Program to Find the Factorial of a Number
# num = int(input('Enter a number'))
# fact = 1
# for i in range(1,num+1):
#     fact = fact * i
#
# print(fact)

# 17--Python Program to Display the multiplication Table
# num = int(input('Enter a number: '))
# for i in range(1,11):
#     print('{0} X {1} = {2}'.format(num,i,num*i))

# 18--Python Program to Print the Fibonacci sequence
# nterms = int(input("Enter how many terms do you want of fibonacci Series: "))
# n1 = 0
# n2 = 1
# for i in range(1, nterms + 1):
#     print(n1)
#     next = n1 + n2
#     n1 = n2
#     n2 = next

#19--Python Program to Check Armstrong Number
num = int(input('Enter a Number: '))
n = len(str(abs(num)))
sum = 0
temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** n
    temp //= 10

if sum == num:
    print('this number is armstrong Number.')
else:
    print('This number is not armstrong Number.')