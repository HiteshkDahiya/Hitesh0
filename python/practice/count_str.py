# Count the occurrences of each character in a string
str = input("Enter a String: ")
dict = {}
str = str.lower()
for char in set(str):
    n = str.count(char)
    dict.update({char:n})

print(dict)