# # Using Slicing
# str = input("Enter a String:\n")
# print(str[::-1])

# Reverse a given string without using slicing.
str = input("Enter a String:\n")

print("".join(reversed(str)))


#Using loop
# str = input("Enter a String:\n")
# rstr = ""
# for char in str:
#     rstr = char + rstr
#
# print(rstr)

#Usin Recursion
# str = input("Enter a string:\n")
# def reversed_string(str):
#     if len(str) == 0:
#         return ""
#     else:
#         return (reversed_string(str[1:])) + str[0]
#
# print(reversed_string(str))