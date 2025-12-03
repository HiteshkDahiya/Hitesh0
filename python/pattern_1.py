#     *   
#    ***  
#   ***** 
#  *******


# n = 10
# for i in range(1,n+1):
#     print(" " * (n - i),"*" * ((2 * i) - 1) )


# *    
# **   
# ***  
# **** 
# *****

# n = 5
# for i in range(1,n+1):
#     print("*" * i)

n = int(input("Enter a number"))
#
# for i in range(1, n+1):
#     # print(" " * (n-i),end="")
#     # print("*" * (2*i-1),end="")
#     # print(" " * (n-i))
#     print(" " * (n - i), "*" * ((2 * i) - 1), " " * (n-i))



# for i in range(n):
#     print(" " * (i), '*' * (2*(n-i)-1))



# for i in range(n+2):
#     if i < 2:
#         print(' ' * (n-i-1),end='')
#         for j in range(i+1):
#             print('*',end=' ')
#         print()
#     elif i >=2 and i < n:
#         print(' ' * (n-i-1),end='')
#         for j in range(i+1):
#             print('*',end=' ')
#         print()
#         print(' '*(i-2), '* '*(n-i+2))
#     else:
#         print(' ' * (i - 2), '* ' * (n - i + 2))



# task_done = input("\ntask no. you catched:\n")
# if task_done not in ['1','2','3','4','5','6','7','8']:
#         raise Exception("input does not match")
# A = int(task_done)
# print(A)
# not_done = input('Write your work You missed or write "done" if you already updated \n')
# if not_done not in range(1,7):
#     raise Exception("input does not match")
# else:
#     print(not_done)
#
# if 4 not in range(1,6):
#         print("4 is not in range")
# else:
#         print("4 is in range")
# not_done_list = []
# max = 8
# task_done = 6
# while True:
#     not_done = input('Write your work You missed or write "done" if you already updated \n')
#     if not_done == 'done':
#         break
#     if int(not_done)  not in range(1,max+1):
#             raise Exception("input does not match with task no")
#
#     elif int(not_done) not in range(1,int(task_done)+1):
#         raise Exception("task not_done is exceeds done task no.")
#     else:
#         not_done_list.append(int(not_done))



# XXXXXXXXXXXXXXXXXXXXXXXXXXX
# X                         X
# X                         X
# X                         X
# X                         X
# X                         X
# X                         X
# X                         X
# XXXXXXXXXXXXXXXXXXXXXXXXXXX

# n = int(input("Enter a number....."))

# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == 1 or i == n:
#             if j in range(1,n):
#                 print("*",end="")
#             else:
#                 print("*")
#
#         else:
#             if j == 1:
#                 print("*",end="")
#             elif j in range(2,n):
#                 print(" ",end="")
#             else:
#                 print("*")


# X       X
# X       X
# X       X
# X       X
# XXXXXXXXX
# X       X
# X       X
# X       X
# X       X

# for i in range(1,n+1):
#     m = (n//2) + 1
#     if i == m:
#         for j in range(1,n+1):
#             if j < n:
#                 print('x',end='')
#             else:
#                 print('x')
#     else:
#         for j in range(1,n+1):
#             if j == 1:
#                 print('x',end='')
#             elif j == n:
#                 print('x')
#             else:
#                 print(' ',end='')





# n = int(input("Enter a Even Number for better shape:"))
# n = 7
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == int(n/2+1):
#             if j in range(1,n):
#                 print("*",end="")
#             else:
#                 print("*")
#         else:
#             if j ==1 :
#                 print("*",end="")
#             elif j in range(2,n):
#                 print(" ",end="")
#             else:
#                 print("*")


# XXXXXXXXXXXXXXXX
#        X
#        X
#        X
#        X
#        X
#        X
#        X
# XXXXXXXXXXXXXXXX
# print("\n")
#
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == 1 or i == n:
#             if j in range(1,n):
#                 print("*",end="")
#             else:
#                 print("*")
#         else:
#             if j in range(1,int(n/2)+1):
#                 print(" ",end="")
#             elif j == int(n/2)+1:
#                 print("*")
        

# XXXXXXXXXXXXXXXXX
#         X       
#         X
#         X
#         X
#         X
#         X

# print("\n")
#
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == 1:
#             if j in range(1,n):
#                 print("*",end="")
#             else:
#                 print("*")
#         else:
#             if j in range(1,int(n/2)+1):
#                 print(" ",end="")
#             elif j == int(n/2)+1:
#                 print("*")

# XXXXXXXXXXXXXX
# X
# X
# XXXXXXXXXXXXXX
# X
# X
# XXXXXXXXXXXXXX

# print("\n")
#
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == 1 or i == int(n/2)+1 or i == n:
#             if j in range(1,n):
#                 print("*",end="")
#             else:
#                 print("*")
#         else:
#             if j == 1:
#                 print("*")

# XXXXXXXXXXXXX
# X
# X
# XXXXXXXXXXXXX
#             X
#             X
# XXXXXXXXXXXXX            

# print("\n")
#
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == 1 or i == int(n/2)+1 or i == n:
#             if j in range(1,n):
#                 print("*",end="")
#             else:
#                 print("*")
#         elif i in range(2,int(n/2)+1):
#             if j == 1:
#                 print("*")
#         else:
#             if j in range(1,n):
#                 print(" ",end="")
#             else:
#                 print("*")

# X       X
# X       X
# X       X
# XXXXXXXXX
# X       X
# X       X
# X       X

# print("\n")
#
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i == int(n/2+1):
#             if j in range(1,n):
#                 print("*",end="")
#             else:
#                 print("*")
#         else:
#             if j ==1 :
#                 print("*",end="")
#             elif j in range(2,n):
#                 print(" ",end="")
#             else:
#                 print("*")
