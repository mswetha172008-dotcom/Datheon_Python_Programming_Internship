import random

MAX_MISTAKES = 6

WORDS = [
    "python", "datheon", "variable", "function", "internet",
    "keyboard", "program", "network", "database", "developer",
    "algorithm", "software", "computer", "terminal", "compiler",
]

STAGES = [
    r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
    r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]


def load_words(filename="words.txt"):
    """Load words from a file if it exists, otherwise use the built-in list."""
    try:
        with open(filename, "r") as f:
            words = [w.strip().lower() for w in f
                     if w.strip().isalpha() and len(w.strip()) >= 4]
        if words:
            return words
    except OSError:
        pass
    return WORDS


def choose_word(words):
    """Pick a random secret word."""
    return random.choice(words)


def mask_word(secret, guessed):
    """Return the word with unguessed letters hidden, e.g. _ A _ H E O N."""
    return " ".join(ch.upper() if ch in guessed else "_" for ch in secret)


def get_guess(guessed):
    """Ask for a valid new letter. Repeated letters are not penalised."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter (a-z).")
        elif guess in guessed:
            print(f"You already guessed '{guess}'. Try another letter.")
        else:
            return guess


def show_status(secret, guessed, mistakes):
    """Display the gallows, the masked word and the guessed letters."""
    print(STAGES[mistakes])
    print("\nWord:", mask_word(secret, guessed))
    print("Guessed letters:", " ".join(sorted(guessed)) or "-")
    print(f"Attempts left: {MAX_MISTAKES - mistakes}\n")


def play_game(words):
    """Play one round. Return True if the player wins."""
    secret = choose_word(words)
    guessed = set()
    mistakes = 0

    while mistakes < MAX_MISTAKES:
        show_status(secret, guessed, mistakes)
        guess = get_guess(guessed)
        guessed.add(guess)

        if guess in secret:
            print("Good guess!")
            if all(ch in guessed for ch in secret):
                print("\n==============================")
                print("   VICTORY! You saved him!")
                print(f"   The word was: {secret.upper()}")
                print("==============================")
                return True
        else:
            mistakes += 1
            print("Wrong guess!")

    print(STAGES[MAX_MISTAKES])
    print("\n==============================")
    print("   DEFEAT! Game over.")
    print(f"   The word was: {secret.upper()}")
    print("==============================")
    return False


def main():
    print("=== HANGMAN WORD GUESSING GAME ===")
    words = load_words()
    try:
        while True:
            play_game(words)
            again = input("\nPlay again? (y/n): ").strip().lower()
            if again != "y":
                print("Thanks for playing. Goodbye!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\nGame stopped. Goodbye!")


if __name__ == "__main__":
    main()
