import random
from colorama import Fore, Style

Logo = r"""
________        .__        
\_____  \  __ __|__|_______
 /  / \  \|  |  \  \___   /
/   \_/.  \  |  /  |/    / 
\_____\ \_/____/|__/_____ by Mago51
       \__>              \/



"""

Health = 3
Health3Bar = r"♡♡♡"
Health2Bar = r"♡♡"
Health1Bar = r"♡"


def display_logo():
    print(Fore.RED + Logo + Style.RESET_ALL)


def game():
    global Health
    randomZahl = random.randint(1, 10)

    display_logo()
    print(Fore.LIGHTCYAN_EX + "Welcome to the Random Quz Game!")
    print("I have selected a random number between 1 and 10.")
    print("You have " + str(Health) + " lives to guess the correcvt number." + Style.RESET_ALL)

    while Health > 0:
        if Health == 3:
            health = Health3Bar
        elif Health == 2:
            health = Health2Bar
        elif Health == 1:
            health = Health1Bar
        else:
            health = "No lives left!"

        print(Fore.RED + health + Style.RESET_ALL)

        try:
            guess = int(input(Fore.RESET + "Enter your guess: "))
            if guess < 1 or guess > 10:
                print("Please guess a number between 1 and 10.")
                continue

            if guess == randomZahl:
                print(Fore.LIGHTGREEN_EX + "Congratulatons, you guessed the correct number!" + Style.RESET_ALL)
                break
            else:
                Health -= 1
                if Health > 0:
                    print(Fore.LIGHTRED_EX + "Wrong guess, Try again. Lives left: " + str(Health) + Style.RESET_ALL)
                else:
                    print(Fore.LIGHTRED_EX + "Game Over, The correct number was " + str(randomZahl) + "." + Style.RESET_ALL)
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 10.")

game()
