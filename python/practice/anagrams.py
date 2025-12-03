str1 = "mugatoKMp"
str2 = "gatuomkpm"
str1 = str1.lower()
str2 = str2.lower()
# dict1 = {}
# dict2 = {}
# for a in list(str1):
#     dict1.update({a:str1.count(a)})
# for a in list(str2):
#     dict2.update({a:str2.count(a)})

# if dict1 == dict2:
#     print("Yes, This two String are anagrams.")
# else:
#     print("No, this two strings are not anagrams.")
if sorted(str1) == sorted(str2):
    print("Yes, This two String are anagrams.")
else:
    print("No, this two strings are not anagrams.")