import random
playing = True
number = str(random.randint(0, 9 ))
print("I will randomly generate a number from 0 - 9, and when you guess the right answer you win")
while playing:
    guess = input("Enter your guess  : ")
    if number == guess:
        print(f"You win! You guessed the number correctly! The number was {number}")
        break
    else:
        print("You guessed the wrong number, try again")