import random

print("=" * 20)
print("      HANGMAN     ")
print("=" * 20)
stages = [
r"""
  +---+
  |   |
      |
      |
      |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
""",
r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
"""
]

with open("TASK 1/words.txt", encoding="utf-8") as file:
    lines = file.read().splitlines()

words = []
for word in lines:
    if len(word) >= 5 and len(word) <= 10 and word.isalpha():
        words.append(word)

name = input("Enter player's name: ").title()
print(f"Hello, {name}!")
print("----------------------")
print("Try to guess your word in 6 attempts!")

secret_word = random.choice(words)
guessed_letters = set()
lives = 6

while lives > 0:
    print(stages[6 - lives])  
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display = display + letter + " "
        else:
            display = display + "_ "
    print(display)

    if "_" not in display:
        print("You win! The word is", secret_word)
        break

    guess = input("Guess a letter: ").lower()

    # Check 1: must be exactly one letter
    if len(guess) != 1 or not guess.isalpha():
        print("Please type exactly one letter.")
        continue

    # Check 2: must not be guessed already
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.add(guess)

    if guess in secret_word:
        print("Correct!")
    else:
        lives = lives - 1
        print("Wrong!")
    print("Lives left:", lives)

if lives == 0:
    print(stages[6])                         
    print("Game over! The word was", secret_word)