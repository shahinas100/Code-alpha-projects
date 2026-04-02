import random

# List of possible words
words = ["python", "hangman", "computer", "programming", "developer"]

# Choose a random word
secret_word = random.choice(words)
guessed_letters = []
attempts = 6

print("Welcome to Hangman!")

while attempts > 0:
    # Display current progress
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
        print("\nWord:", display_word)

        # Check if user has won
    if "_" not in display_word:
        print("Congratulations! You guessed the word:", secret_word)
        break

     # Get user guess
    guess = input("Enter a letter: ").lower()

    # Validate input
    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("Good guess!")
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

# If attempts run out
if attempts == 0:
    print("\nGame Over! The word was:", secret_word)