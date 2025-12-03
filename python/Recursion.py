
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     else :
#         return n * factorial(n-1)
#
# print(factorial(5))

result = 0
def sum(n):
    global result
    while True:
        if n == 0:
            break
        else:
            result = result + n
            n -= 1

sum(5)
print(result)