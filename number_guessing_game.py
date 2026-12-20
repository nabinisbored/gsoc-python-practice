import random
secret_number=random.randint(1,20)
attempts=0
while True:
    guess=int(input("Guess the number(1-20): "))
    attempts+=1
    if guess>secret_number:
        print("Too high!")
    elif guess<secret_number:
        print("Too low!")
    else:
        print("Congratulations! You guessed it correctly!")
        break
    if attempts==5:
        print("Game Over! The secret number is", secret_number)
        break