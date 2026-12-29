# Hangman Game - Python
A word guessing game developed using Python.

The player is given six chances to guess the secret word by entering individual letters or by guessing the complete word , both methods can be used during the game.
## Features - Version 2
- Random selection of hidden words.
- Supports words of different lengths.
- Six chances to guess the hidden word.
- Supports both individual-letter and complete-word guesses.
- Repeated guesses don't cost a life
- Handles uppercase and lowercase input.
- Validates input and rejects non-alphabetic guesses.
- Detects win and loss conditions.  
## Features - Version 3
- Shows the word as blanks, filling in letters as you guess them
- Accepts single letters or the whole word
- Allows six wrong guesses and shows how many remain
- Repeated guesses don't cost a chance
- Handles uppercase and lowercase input
- Asks again if the input isn't alphabetic
- Ends with a win message, or reveals the word if you lose
- Organised into two files, with the game flow separate from the functions (new in this version)
## Technologies Used
- Python 3
- VS Code
- Git
- GitHub
## Project Structure
```text 
Hangman
├── hangmanversion2.py  #Improved version supporting variable-length words,
│                        letter guesses, complete-word guesses, and duplicate detection.
├── hangmanversion3.py  # Modular version containing the main game flow,
│                        word selection, game initialization, and win/loss handling.  
├── hangman_functions.py #Contains reusable functions for displaying the word,
│                        validating user input, and processing guesses. 
└── README.md           #Contains an overview of the project and explains its features, technologies used, and 
                        instructions for running the game.

```
## How to Run
Make sure Python 3 is installed, then run:

### Version 2 (single file)

    python hangmanversion2.py

### Version 3 (split into functions)

    python hangmanversion3.py

Version 3 needs `hangman_functions.py` in the same directory. You don't run that file yourself.

