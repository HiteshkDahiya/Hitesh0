# Implement a function that rotates a list by k positions
# list i want = [5,6,6,6,7,8,9,0,1,2,3,4]

list = [1,2,3,4,5,6,6,6,7,8,9,0]
# n = len(list)
# list1 = []
# for i in range(n):
#     b = i + (n - 8)
#     if b >= n:
#         b = b - n
#         list1.insert(i,list[b])
#     else:
#         list1.insert(i,list[b])
#
# list = list1
# print(list)
#
# #AI method or short method
#
def rotates_list(list,k):
    return list[-k:] + list[:-k]

list = rotates_list(list,8)
print(list)

