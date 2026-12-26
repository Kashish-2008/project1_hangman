import random
from hangman_words import word_list
from hangman_art import stages, logo

print(logo)

lives= 6


chosen_word= random.choice(word_list)
print(chosen_word)

word_length= len(chosen_word)

placeholder= " "
for position in range(word_length):
    placeholder += " _"
print(placeholder)

game_over= False
correct_letters= []

while not game_over:


    print(f"you have {lives} lives left")    
    guess= input("choose a letter: ").lower()
    print(guess)

    if guess in correct_letters:
        lives -= 1
        print("you have already guessed it right")


    display = ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    print(display)

    if guess not in chosen_word:
        lives -= 1
        print("you guessed {guess}, that is not in the word, you lost your life")
        if lives ==0 :
            game_over= True
            print("You lose. it was {chosen_word}")


    if "_" not in display:
        game_over= True
        print("you win")


    print(stages[lives])