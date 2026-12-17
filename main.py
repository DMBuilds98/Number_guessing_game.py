import random

print("Welcome to number guessing game.\n")

while True:
    print("Please select a difficulty: \n")
    print("1.Easy (1-5)")
    print("2.Medium (1-10)")
    print("3.Hard (1-20)")
    level = int(input("\nPlease select a level (1-3): "))

    if level == 1:
        print("\nYou selected Easy level. (1-5)")
        right_number = random.randint(1,5)
    elif level == 2:
        print("\nYou selected Medium level. (1-10)")
        right_number = random.randint(1,10)
    elif level == 3:
        print("\nYou selected Hard level. (1-20)")
        right_number = random.randint(1,20)
    print("I've picked a number for you to guess!")


    guessed_number = int(input("Guess a number: "))
    counted_guesses = 1

    while guessed_number != right_number:
        if guessed_number > right_number:
            print("Incorrect guess. Try a smaller number.")
        elif guessed_number < right_number:
            print("Incorrect guess. Try a bigger number. ")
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
