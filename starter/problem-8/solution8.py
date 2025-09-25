def guessing_game():
    number_to_guess = 7
    user_guess = int(input("Guess a number between 1 and 10: "))
    if user_guess < number_to_guess:
        print("Your guess is almost there!")
    elif user_guess > number_to_guess:
        print("Your guess is too high!")
    else:
        print("Congratulations! You guessed the correct number!")

guessing_game()