import random

attempt_lists= []

def Show_score():
    if len(attempt_lists) <=0:
        print("There's currently no high score,it's your to grab!!!")
    else:
        print("The current high score is{} attempts".format(min(attempt_lists)))

def start_game():
    random_number = random.randint(1, 18)
    print("Hey There! Welcome to the game of guesses!")

    user_name = input("Please enter your username:")
    wanna_play = input(f"Hi, {user_name,} would you like to play the guessing game? Please Enter (Yes/No)")

    attempts = 0
    Show_score()
    while wanna_play.lower() == "yes":
        try:
            guess = int(input("Pick a number between 1 and 18"))
            if guess <1 or guess > 18:
                raise ValueError ("Please guess a number within the given range")
            if guess == random_number:
                print("Congrats!You guessed it right!")
                attempts+=1
                attempt_lists.append(attempts)

                print("It took you {} attempts".format(attempts))

                play_again = input("Would you like to play again, please enter yes or no")
                attempts = 0
                Show_score()
                random_number = random.randit(1,18)

                if play_again.lower == "no":
                    print("thats cool, have a nice day")
                    break

            elif guess<random_number:
                print("Its higher")
                attempts +=1
            else:
                print("its lower")
                attempts +=1
        except ValueError as err:
            print("Oh! That is not a valid value.Please try  again")
            print(f"{err}")
    else:
        print("thats cool,good day")

if __name__== "__main__":
    start_game()
