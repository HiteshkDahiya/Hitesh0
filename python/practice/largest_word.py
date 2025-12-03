# Find the longest word in a sentence
import  re
str = input("Enter your Sentence: ")
words = re.split(r'[,\s]',str)
b = 0
for a in words:
    if len(a) > b:
        b = len(a)
        b1 = a

print(f"longest word in sentence '{str}' is '{b1}' with length of '{b}'")
