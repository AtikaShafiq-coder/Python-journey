
# number guessing game
import random 
num = random.randint(1,100)
#guess = None
tries = 0
while True: # while guess!=num   you will write also in this form 
    guess = int(input("Guess the number (1-100): "))
    tries += 1
    if guess < num:
        print("Too low!")
    elif guess > num:
        print("Too high!")
    else:
        print("Congratulations! You guessed the number in", tries, "tries.")
        break
