# Datheon Python Programming Internship

## Task 1: Hangman (Console Game)

Hangman is a word-guessing game. The computer picks a secret word, and the player guesses it one letter at a time before running out of lives. This version runs in the terminal and is written in Python using only the standard library.

### Features
- Welcome title and player name greeting
- Secret word chosen at random from a word list ('words.txt`), filtered to words of 5 to 10 letters
- 6 lives, with ASCII gallows art that builds up on each wrong guess
- Blanks fill in as you guess correctly (for example `c _ m _ _ _ _ _`)
- Input checks: rejects anything that is not exactly one letter
- Repeated letters are caught, so no life is lost twice for the same guess
- Win and game-over screens that reveal the word

### How to run
1. Install Python 3.
2. Open a terminal in the main project folder (the one that contains `TASK 1`).
3. Run:
   ```
   python "TASK 1/hangman.py"
   ```

### Project structure
```
Datheon_Python_Programming_Internship/
├── README.md
└── TASK 1/
    ├── hangman.py
    └── words.txt
```

### What I learned
- How to nest `while` loops, `for` loops and `if` statements inside each other
- How to use triple-quoted strings with the `r` prefix to print multi-line ASCII art
- How to read a file with `with open(...)`, and how file paths work
- How to use sets, lists and string methods such as `.lower()`, `.title()` and `.isalpha()`

### Challenges
At first I mixed up my variable names and made mistakes in how the word display was printed. I also had trouble getting Python to find the words file because of the folder it was running from. Fixing these taught me to read error messages carefully and test my code often.