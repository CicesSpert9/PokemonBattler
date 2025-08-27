# import libraries
import random

# Constants
MAX_GUESSES = 6

# Global Variables 
secret_word = '' 
letters_guessed = []

# function to get the word to play with
def get_word():
    words = ["apple", "orange", "python", "happy", "birthday", "random", "life", "string", "list"]
    # Choosing the word randomly
    word = random.choice(words)
    # return the word so that it is used
    return word

def word_guessed():
# Set up variables
    global secret_word
    global letters_guessed
    
    # Loop through each letter in the secret word
    for letter in secret_word:
        # If any letter hasn't been guessed yet
        if not (letter in letters_guessed):
            return False # The word has not been fully guessed yet
    # All letters have been guessed correctly
    return True
def print_guessed():
    global secret_word
    global letters_guessed
    guessed_word = []

    # Loop through each letter in the secret word
    for letter in secret_word:
        # If letter has been guessed we're going to append the letter into the dashes
        if letter in letters_guessed:
            guessed_word.append(letter)
        else:
            # Otherwise hide the guessed letters
            guessed_word.append("-")
    # Print the word as a string
    print("".join(guessed_word))
def play_hangman():
    global secret_word
    global letters_guessed
    mistakes_made = 0
    play_game = True

    secret_word  = get_word()
    
    while play_game:
        print("You have %d guesses left." % (MAX_GUESSES - mistakes_made))
        print_guessed()
        
        guess = input("Enter a letter: ").lower()
        while guess in letters_guessed:
            print("You have already guessed letter %s." % guess)
            guess = input("Enter a different letter: ").lower()
        
        letters_guessed.append(guess)
        if guess in secret_word:
            print("There is a %s" % guess)
            if word_guessed():
                print(secret_word)
                print("You won!")
                play_game = False
        else:
            mistakes_made += 1
            print("There is no %s" % guess)
            if mistakes_made == MAX_GUESSES:
                print("Game over")
                play_game = False
play_hangman()