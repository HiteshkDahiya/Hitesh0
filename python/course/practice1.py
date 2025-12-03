def calculator():
   while True:
      print("This is a basic calculator with 4 operation--")
      x = input("\t\t\tchoose 1 for addition\n\t\t\tchoose 2 for substraction\n\t\t\tchoose 3 for multiplication\n\t\t\tchoose 4 for division\n\t\t\tchoose 5 to exit\n")
      if x not in ['1','2','3','4','5']: 
         print("Invalid Input")
      else:
         if x == '5':
            break
         try:
            a = int(input("\nPlease Enter a Number: "))
            b = int(input("please Enter a second Number: "))
            print("\n")
         except ValueError:
            print("Enter a numrical Value")
            continue
            
         if x == '1':
            print(f"your result is {a} + {b} = {a + b}")

         elif x == '2':
            print(f"your result is {a} - {b} = {a - b}")

         elif x == '3':
            print(f"your result is {a} * {b} = {a * b}")

         elif x == '4':
            if b == 0:
               print("Error:Division by Zero is not defined")
            else:
               print(f"your result is {a} / {b} = {a / b}.")
calculator()

# ----------------------


