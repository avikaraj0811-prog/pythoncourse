import random
decison = True
while decison :
    user_action = input("Rock, paper or scissors, you shoot!   ")
    
    possible_action = ["ROCK", "PAPER", "SCISSORS"]
    computer_action = random.choice(possible_action)
    if user_action != "ROCK" or "SCISSORS" or "PAPER":
        print("Wrong input, try again.")
    else:
        print(f"You choose {user_action}!")
        print(f"The computer choose {computer_action}!")
        if user_action == computer_action:
                print("Tie! Again!")
        elif user_action == "ROCK":
            if computer_action == "SCISSORS":
                    print("You win! Again!")
            else:
                    print("You lose! Again!")
        elif user_action == "PAPER":
            if computer_action == "ROCK":
                    print("You win! Again!")
            else:
                    print("You lose! Again!")
        elif user_action == "SCISSORS":
            if computer_action == "PAPER":
                    print("You win! Again!")
            else:
                    print("You lose! Again!")               
                   
    play_again = input("Type'Yes' or 'No' whether you want to play or not.    ")
    if play_again != "Yes" or "yes":
                break
