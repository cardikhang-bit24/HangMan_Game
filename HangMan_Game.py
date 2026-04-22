import random
from Word_list import words
from Hangman_art import art
def display_art(wrong_guess):
    print("*********************")
    for line in art[wrong_guess]:
        print(line)
    print("*********************")
def display_hint(hint):
    print(" ".join(hint))
def display_answer(answer):
    print(" ".join(answer))
def main():
    is_running = True
    answer = random.choice(words)
    hint = ["_"]*len(answer)
    wrong_guesses = 0
    guessed_letter = set()
    while is_running:
        display_art(wrong_guesses)
        display_hint(hint)
        guess = input("Enter a letter: ")
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input")
            continue
        elif guess in guessed_letter:
            print("You already guessed this letter")
            continue
        guessed_letter.add(guess)
        if guess in answer:
            for i in range(len(answer)):
                 if answer[i]== guess:
                      hint[i]= guess
        else:
            wrong_guesses += 1
        if "_" not in hint:
            print("You win! The word was: ", answer)
            is_running = False
        else:
            if wrong_guesses>= len(art)-1:
                print('You lost')
                display_answer(answer)
                is_running = False
if __name__ == "__main__":
    main()

