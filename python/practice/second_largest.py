# Find the second largest element in a list
len = int(input("Enter length of list:\n"))
list = []
for i in range(len):
    item = int(input(f"Enter {i+1} item for list: "))
    list.append(item)

# First
max = 0
sec = 0
for n in list:
    if n > max:
        sec,max = max,n
    elif sec < n < max:
        sec = n 

        
print(f"Second largest number in list is {sec}")
    
print(f"bigest item in list is {max}")

#Second
list.sort(reverse=True)
print(list[1])