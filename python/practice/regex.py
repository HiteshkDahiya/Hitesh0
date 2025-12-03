import re
text = "Contact us at support@example.com or sales@shop.com. Avoid emails like test@com or user@@domain.com."
x = re.findall(r'[a-z]+@[a-z]+\.\w+',text)
# print(x)

text2 = "Call me at +91 9876543210 or 987-654-3210. Avoid numbers like 12345 or 9198765432100."
y = re.findall(r'\b(?:\+91[\s-]?|91[\s-]?)?[6-9]\d{2}[\s-]?\d{3}[\s-]?\d{4}\b',text2)
# print(y)

#Enter a right password with at least one uppercase,at least one lowercase letter at least one numrical value and allow special character:
password = input("Enter your password: ")
pattern = r'[a-zA-Z0-9@#$%&*!]{8,16}'
x = re.fullmatch(pattern,password)
y = re.search(r'[a-z]',password)
z = re.search(r'[A-Z]',password)
p = re.search(r'[0-9]',password)
q = re.search(r'[@#$%&*!]',password)

if (x and y and z and p and q):
    print("password updated")
else:
    print('Wrong password')

# Write a regex pattern to extract all valid dates from a given text in the format:
# DD/MM/YYYY
# DD-MM-YYYY
# DD.MM.YYYY
# The day (DD) should be 01–31, month (MM) 01–12, and year (YYYY) 1900–2099

text3 = "11/02/1990  11/22/1990 11/12/1888 32/01/1990 28/08/2022 20/02/2025 25/26/2024  11-02-1990  11-22-1990 1-12-1888 32-12-1990 28-08-2022 20-02-2025 25-26-2024  11.02.1990  11.22.1990 11.12.1888 32.12.1990 28.08.2022 20.02.2025 25.26.2024" 

pattern = r'\b(?:0[1-9]|[1-2][0-9]|3[0-1])[-/.](?:0[1-9]|1[0-2])[-/.](?:19|20)\d{2}\b'


x = re.findall(pattern, text3)
# print(x)

# Regex Challenge:
# Write a regex pattern to extract all valid IPv4 addresses from a given text.

# IPv4 format: X.X.X.X, where each X is 0-255
# Example valid IPs: 192.168.1.1, 255.255.255.255, 0.0.0.0
# Example invalid IPs: 256.100.50.25, 192.168.300.1, ...1.1

text4 = "192.16.1.1, 255.25.255.255, 0.0.0.0, 256.100.50.25, 192.168.300.1, ...1.1"
pattern = r'\b(?:[0-1][0-9]?[0-9]?|2[0-5]?[0-5]?)\.(?:[0-1][0-9]?[0-9]?|2[0-5]?[0-5]?)\.(?:[0-1][0-9]?[0-9]?|2[0-5]?[0-5]?)\.(?:[0-1][0-9]?[0-9]?|2[0-5]?[0-5]?)\b'

x = re.findall(pattern, text4)

print(x)