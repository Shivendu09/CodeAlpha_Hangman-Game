# CodeAlpha Task 1: Hangman Game
# Author: [Your Name]
# Internship: CodeAlpha Python Programming Internship
# Description:
# A simple text-based Hangman game where the player guesses a random word.
# The player can make a maximum of 6 incorrect guesses.

import sys
import io
import random

# Ensure stdout uses UTF-8 on Windows consoles so emojis don't cause UnicodeEncodeError
try:
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
except Exception:
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# --- List of predefined words ---
words = ["python", "developer", "hangman", "program", "internship"]

# --- Randomly choose one word from the list ---
word = random.choice(words)
word_letters = set(word)       # Unique letters in the chosen word
guessed_letters = set()        # Letters the player has guessed
attempts = 6                   # Number of allowed wrong guesses

print("🎯 Welcome to CodeAlpha Hangman Game 🎯")
print("Guess the word, one letter at a time!")
print(f"You have {attempts} incorrect guesses allowed.\n")

# --- Main game loop ---
while len(word_letters) > 0 and attempts > 0:
    # Show the current guessed word (with underscores for missing letters)
    display_word = [letter if letter in guessed_letters else '_' for letter in word]
    print("Word:", ' '.join(display_word))
    print(f"Guessed letters: {' '.join(sorted(guessed_letters))}")
    print(f"Remaining attempts: {attempts}")

    # Ask for player input
    guess = input("\nEnter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter only one valid alphabet letter.\n")
        continue

    # If the letter has already been guessed
    if guess in guessed_letters:
        print("You already guessed that letter! Try another one.\n")
        continue

    # Add guessed letter
    guessed_letters.add(guess)

    # Check if the guessed letter is in the word
    if guess in word_letters:
        word_letters.remove(guess)
        print("✅ Good guess!\n")
    else:
        attempts -= 1
        print("❌ Wrong guess!\n")

# --- Game Over Messages ---
if attempts == 0:
    print("😞 Out of attempts! You lost.")
    print(f"The correct word was: {word}")
else:
    print(f"🎉 Congratulations! You guessed the word '{word}' correctly!")

print("\nThanks for playing the CodeAlpha Hangman Game!")
