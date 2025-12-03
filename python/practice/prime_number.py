n = int(input("Enter a integer number to check it is prime number or not:\n"))
for i in range(2,n):
    if n % i == 0:
        print(f"Given number {n} is not a prime number.")
        break
else:
    print(f"Given number {n} is prime number.")
