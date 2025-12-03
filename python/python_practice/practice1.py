txt = "Hello my name is hitesh kumar dahiya and i am here to test some string methods."
txt1 = 5555
txt2 = "My name is Ståle"
txt3 = "hello\tworld"
txt4 = 'hello my name is {} {}'
dict1 = ['hello','my','name','hitesh.']
print(txt.capitalize())
print(txt.title())
print(txt.casefold())
print(txt.center(100,'O'))
print(txt.count('h'))
print(txt.encode())
print(txt2.encode())
print(txt.endswith('s'))
print(txt.endswith('.'))
print(txt3)
print(txt3.expandtabs(2))
print(txt3.expandtabs(8))
print(txt3.expandtabs(18))
print(txt.find('hello'))  #--> gives -1 when 'hello' is not found
print(txt.find('Hello'))
print(txt4.format("hitesh","dahiya"))
print(txt.index("H"))
# print(txt.index("q"))   --> gives an error because q is not exist in string
# isalnum(),isalpha(),isascii(),isdecimal(),isdigit(),isidentifier(),islower(),isnumeric(),isprintable(),isspace(),istitle(),isupper() --> check  methods return True or False
print('$'.join(dict1))
print(txt.ljust(100),'hello')
print('hello',txt.rjust(100))
dict2 = str.maketrans('h','k')
print(txt.translate(dict2))
print(txt.split('name'))
print(txt.partition('name'))
print(txt.splitlines())
#replace(),rfind(),rindex(),rsplit(),rstrip()
print(txt.strip())
print(txt.swapcase())
print(txt.upper())
print(txt.zfill(100))