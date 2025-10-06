import random
from ascii_art import STAGES

WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word():
    return WORDS[random.randint(0, len(WORDS) - 1)]

def display_game_state(mistakes, secret_word, guessed_letters):
    print(STAGES[mistakes])
    display_word = " ".join([letter if letter in guessed_letters else "_" for letter in secret_word])
    print("Word:", display_word)
    print("\n")

def get_valid_guess(guessed_letters):
    """Prompts user until a single alphabetical character is entered."""
    while True:
        guess = input("Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetical character.\n")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try another letter.\n")
        else:
            return guess

def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    mistakes = 0
    max_mistakes = len(STAGES) - 1

    print("Welcome to Snowman Meltdown!")

    while True:
        display_game_state(mistakes, secret_word, guessed_letters)
        guess = get_valid_guess(guessed_letters)
        guessed_letters.append(guess)

        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.\n")
        else:
            mistakes += 1
            print(f"Wrong guess! '{guess}' is not in the word.\n")

        if all(letter in guessed_letters for letter in secret_word):
            display_game_state(mistakes, secret_word, guessed_letters)
            print("Congratulations! You saved the snowman! ❄️\n")
            break

        if mistakes >= max_mistakes:
            display_game_state(mistakes, secret_word, guessed_letters)
            print(f"Oh no! The snowman melted. The word was '{secret_word}'.\n")
            break

def start_game():
    """Runs the game and asks if the user wants to replay."""
    while True:
        play_game()
        replay = input("Do you want to play again? (y/n): ").lower()
        if replay != "y":
            print("Thanks for playing Snowman Meltdown! Goodbye!")
            break
