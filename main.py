def number_guessing_game():
    import random

    print("Welcome to Number Guessing Game.")

    while True:
        print("Please select a difficulty: ")
        print("1.Easy (1-5)")
        print("2.Medium (1-10)")
        print("3.Hard (1-20)")
        print("4. Choose your own difficulty!: ")
        level = int(input("\nPlease select a level (1-4): "))

        if level > 4 or level < 1:
            print("Invalid selection. Please choose a valid Level")
            level = int(input("Please select a level (1-4): "))
            continue
        elif level == 1:
            print("\nYou selected Easy level. (1-5)")
            lowest_number = 1
            highest_number = 5
            right_number = random.randint(1,5)
        elif level == 2:
            print("\nYou selected Medium level. (1-10)")
            lowest_number = 1
            highest_number = 10
            right_number = random.randint(1,10)
        elif level == 3:
            print("\nYou selected Hard level. (1-20)")
            lowest_number = 1
            highest_number = 20
            right_number = random.randint(1,20)
        elif level == 4:
            print("You selcted to choose your own difficulty!\n")
            lowest_number = int(input("Select the lowest possible number: "))
            highest_number = int(input("Select the highest possible number: "))
            if lowest_number >= highest_number:
                print("Invalid range. Try again.")
            else:
                right_number = random.randint(lowest_number, highest_number)
        print("\nI've picked a number for you to guess!")
        


        guessed_number = int(input("Guess a number: "))
        counted_guesses = 1

        while guessed_number != right_number:
            if guessed_number > right_number:
                print("Incorrect guess. Try a smaller number.")
            elif guessed_number < right_number:
                print("Incorrect guess. Try a bigger number. ")
            if guessed_number > highest_number:
                print("Invalid range. That number was too high!")
            elif guessed_number < lowest_number:
                print("Invalid range. That number was too low!")
            print("Give it another shot!")
            guessed_number = int(input("Guess a number: "))
            counted_guesses += 1

        print("\nCorrect guess.\n")
        print(f"You guessed the number in: {counted_guesses} tries!")
        print("You won. Thank you for playing.")
        print(f"The number was: {right_number}\n")
        play_again = input("Play again? (y/n): ").lower()
        if play_again == "y":
            print("Restarting game! \n")
        else:
            print("Thank you for Playing!\n")
            break


number_guessing_game()
