# f = open("C:\\Users\\admin\\Desktop\\Umang\\welcome2.txt")
# print(f.read())
# f.close()

# f = open("welcome.txt","a")
# f.write("\nHello,this text is to append the text that is already exists in welcome.txt")
# f.close()

# f = open("welcome.txt")
# print(f.read())
# f.close()

# f = open("welcome.txt","w")
# f.write("\nThis will overwrite everthing that exists in welcome.txt")
# f.close()

# f = open("welcome.txt")
# print(f.read())
# f.close()

import os

os.remove("welcome.txt")

#os.rmdir("C:\\Users\\admin\\Desktop\\Umang")