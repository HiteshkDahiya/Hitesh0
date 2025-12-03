# x = "aasdffdsaa"
# n = len(x)
# t = 0
# for i in range(int(n/2) + 1):
#     if x[i] == x[n-i-1]:
#         continue
#     else:
#         t = 1
#
# if t:
#     print("Not palindrome")
# else:
#     print("palindrome")


# x = 'MADAM'
# A = []
# for a in x:
#     A.append(a)
# B = A.copy()
# B.reverse()
# if A == B:
#     print("palindrome")
# else:
#     print("not palindrome")

# name = "Hitesh Dahiya"
# vowels = ['a','e','i','o','u']
# a = 0
# e = 0
# i = 0
# o = 0
# u = 0
# for x in name:
#     if x in vowels:
#         if x == 'a':
#             a += 1
#         elif x == 'e':
#             e += 1
#         elif x == 'i':
#             i += 1
#         elif x == 'o':
#             o += 1
#         elif x == 'u':
#             u += 1
#
# print('a: ',a)
# print('e: ',e)
# print('i: ',i)
# print('o: ',o)
# print('u: ',u)

list1 = [1,4,5,77,3,4,44]
max = 0
for a in list1:
    if a > max:
        max = a

print(max)