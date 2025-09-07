import random

# Predefined list of words
words = ["apple", "banana", "orange", "grape", "mango"]

# Randomly select one word
word = random.choice(words)

# Create a list of underscores for the hidden word
hidden_word = ["_"] * len(word)

# Keep track of guessed letters and attempts
guessed_letters = []
wrong_guesses = 0
max_attempts = 6

print("Welcome to Hangman!")
print("Guess the word letter by letter.")
print("You have", max_attempts, "incorrect guesses allowed.")

# Game loop
while wrong_guesses < max_attempts and "_" in hidden_word:
    print("\nWord:", " ".join(hidden_word))
    print("Guessed letters:", guessed_letters)
    guess = input("Enter a letter: ").lower()

    # Check for valid input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check if guess is in the word
    if guess in word:
        print("Good guess!")
        for i in range(len(word)):
            if word[i] == guess:
                hidden_word[i] = guess
    else:
        print("Wrong guess!")
        wrong_guesses += 1

    print("Incorrect guesses left:", max_attempts - wrong_guesses)

# End of game
if "_" not in hidden_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over! The word was:", word)
