import random

from ascii_art import STAGES

# List of secret words
WORDS = ['python', 'git', 'github', 'snowman', 'meltdown']

# Maximum Mistakes to survive
GAME_OVER_MISTAKES = 3


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def get_guess():
    """Ask for a letter until a single alphabetical character is entered."""
    while True:
        guess = input('Guess a letter: ').lower()
        if len(guess) == 1 and guess.isalpha():
            return guess
        print('You can only guess one letter per round!')


def display_game_state(mistakes, secret_word, guessed_letters):
    """Display the snowman stage and the word with guessed letters revealed."""
    print(STAGES[mistakes])
    # Build a display version of the secret word.
    display_word = ''
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + ' '
        else:
            display_word += '_ '
    print('Word: ', display_word)
    print('\n')


def play_game():
    """Play one round of Snowman Meltdown until the player wins or loses."""
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0

    print('Welcome to Snowman Meltdown!')
    while True:
        display_game_state(mistakes, secret_word, guessed_letters)

        guess = get_guess()
        print('You guessed:', guess)
        if guess in guessed_letters:
            print('You already guessed this letter!')
            continue
        if guess not in secret_word:
            mistakes += 1
        guessed_letters.append(guess)

        all_guessed = True
        for letter in secret_word:
            if letter not in guessed_letters:
                all_guessed = False

        if all_guessed:
            display_game_state(mistakes, secret_word, guessed_letters)
            print('You win!')
            return

        if mistakes >= GAME_OVER_MISTAKES:
            display_game_state(mistakes, secret_word, guessed_letters)
            print(f'Game Over! The word was {secret_word}')
            return
