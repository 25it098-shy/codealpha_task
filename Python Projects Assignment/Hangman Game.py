Python Mini Projects Assignment
Task 1: Hangman Game
import random

words = ["python", "apple", "computer", "college", "student"]
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("Welcome to Hangman!")

while wrong_guesses < max_guesses:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    if "_" not in display_word:
        print("Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in word:
        guessed_letters.append(guess)
    else:
        wrong_guesses += 1

if wrong_guesses == max_guesses:
    print("Game Over! The word was:", word)
