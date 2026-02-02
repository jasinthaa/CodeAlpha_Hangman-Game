import random

# List of predefined words
words = ["python", "coding", "intern", "project", "simple"]

# Choose a random word
word = random.choice(words)
guessed_letters = []
attempts = 6

print("🎯 Welcome to Hangman Game!")
print("You have 6 incorrect guesses.")
print("_ " * len(word))

while attempts > 0:
    guess = input("\nGuess a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter.")
        continue

    # Check if letter already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("Good guess!")
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

    # Display current word status
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print(display_word)

    # Check if user has guessed the word
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word:", word)
        break

# If attempts are over
if attempts == 0:
    print("\n❌ Game Over! The correct word was:", word)
