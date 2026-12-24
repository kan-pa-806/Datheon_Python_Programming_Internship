
import random

# Load words from the text file
def load_words():
    try:
        with open("google-10000-english-no-swears.txt", "r") as file:
            words = [
                word.strip().lower()
                for word in file
                if word.strip().isalpha() and len(word.strip()) >= 3
            ]
        return words

    except FileNotFoundError:
        print("Error: English words file not found!")
        return []


# Hangman ASCII stages
HANGMAN = [
    """
     +---+
         |
         |
         |
        ===
    """,
    """
     +---+
     O   |
         |
         |
        ===
    """,
    """
     +---+
     O   |
     |   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|   |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
         |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===
    """,
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ===
    """
]


# Main game
def play_hangman():

    words = load_words()

    if not words:
        return

    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_attempts = 0
    max_attempts = 6

    print("\n===== HANGMAN WORD GUESSING GAME =====")

    while wrong_attempts < max_attempts:

        print(HANGMAN[wrong_attempts])

        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)
        print("Wrong attempts:", wrong_attempts, "/", max_attempts)

        print("Guessed letters:", " ".join(sorted(guessed_letters)))

        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter only one alphabet letter!")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Correct guess!")

            if all(letter in guessed_letters for letter in secret_word):
                print("\nCongratulations! You won!")
                print("The word was:", secret_word)
                return

        else:
            wrong_attempts += 1
            print("Wrong guess! Try again.")

    print(HANGMAN[wrong_attempts])
    print("\nGame Over! You lost.")
    print("The correct word was:", secret_word)


# Start the game
if __name__ == "__main__":
    play_hangman()
