import random

num = random.randint(1,100)
# print(n)
print("let's play number guessing game")
print("I thinking a number between 1 to 100 and you have to guess it right in 7 attempts")
Total_attempts = 7
attempt = 0

while attempt < 7:
    print(f"You have {Total_attempts-attempt} attempts")
    try:
        guess = int(input("guess the number:"))
    except ValueError:
        print("Wrong Input you have to guess a number between 1 to 100")
        continue

    if guess == num:
        print(f"Congratulation! you take {attempt + 1} attempt to guess it right.")
        break
    elif guess < num:
        print('-----Wrong guess')
        print("-----Guess Higher")
    else:
        print('-----Wrong guess')
        print("-----Guess Lesser")
    attempt += 1
    if attempt == Total_attempts:
        print(f"Sorry! Your attempts are over.Right num was{num}")
