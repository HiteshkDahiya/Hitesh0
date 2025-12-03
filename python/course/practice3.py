# def factorial(n):
    
#     if n < 0:
#         raise ValueError ("Negative Numbers does not have factorial")

#     else:
#         result = 1
        
#         if n == 0 or n == 1:
#             return 1
#         else:
#             for i in range(2,n+1):
#                 result = result * i
               
#         return result
   

# def main():
#     while True:
#         print("Enter -1 to exit")
#         try:
#             number = int(input("Enter a non-negative number to calculate its factorial:"))
#         except:
#             print("Enter a integer number")
#             continue
#         if number == -1:
#             break
#         print(f"Factorial of Number {number} is {factorial(number)}.")
#         break


# main()

def factorial(n):
    result = 1
    if n < 0:
            print("Factorial for negative number does not exit")
            return "Not Exist"
    while True:
        if n == 0 or n == 1:
            break
        else:
            result = result * n
            n -= 1

    return result

# print(factorial(5))

def main():
    while True:
        try: 
            n = int(input("Enter a number to count factorial:  "))
        except:
             print("Enter a Integer number")
             continue
        print(f"Factorial of number{n} is {factorial(n)}")
        break
    
main()