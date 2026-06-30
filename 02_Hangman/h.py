# Hangman Game
import random

# Game functions
def hangman():
    word = random.choice(["brazil", "argentina", "france", "germany", "italy", "spain", "portugal", "netherlands", "belgium", "sweden"])

    validLetters = "abcdefghijklmnopqrstuvwxyz"
    turns = 10
    guessMade = ''

    while len(word) > 0:
        main = ""
        missed = 0

        for letter in word:
            if letter in guessMade:
                main = main + letter
            else:
                main = main + "_" + " "
        if main == word:
            print(main)
            print("Congratulations! You guessed the word correctly!")
            break

        print("Guess the word: ", main)
        guess = input()

        if guess in validLetters:
            guessMade = guessMade + guess

        else:
            print("Enter a valid character")
            guess = input("Guess a letter: ")
        
        # Render block for hangman
        if guess not in word:
            turns = turns - 1
            if turns == 9:
                print("9 Turns left!")
                print("----------")
                print("  /       ")
            
            elif turns == 8:
                print("8 Turns left!")
                print("----------")
                print("   /  0   ")
            
            elif turns == 7:
                print("7 Turns Left!")
                print("----------")
                print("   / __0  ")

            elif turns == 6:
                print("6 Turns Left!")
                print("---------- ")
                print("   / __0__ ")

            elif turns == 5:
                print("5 Turns Left!")
                print("---------- ")
                print("   / __0__ ")
                print("       0   ")
                
            elif turns == 4:
                print("4 Turns Left!")
                print("----------")
                print("   / __0__ ")
                print("       0   ")
                print("        \ ")

            elif turns == 3:
                print("3 Turns Left!")
                print("----------")
                print("   / __0__ ")
                print("       0   ")
                print("      / \ ")

            elif turns == 2:
                print("2 Turns Left!")
                print("----------")
                print("   /_     ")
                print("    __0__ ")
                print("      0   ")
                print("     / \  ")

            elif turns == 1:
                print("1 Turns Left!")
                print("THIS IS YOUR LAST CHANCE")
                print("-------------------------   ")
                print("    /       ")
                print("   /___0__  ")
                print("       0    ")
                print("      / \   ")

            elif turns == 0:
                print("You lost!")
                print("The word was: " + word)
                break
            

# Interface for user:
name = input("Hello! What is your name? ")

print("=================================================")
print("Hello, " + name + "! Welcome to Hangman!")
print("You have 10 chances to guess the word correctly.")
print("Good luck!")
print("=================================================")
hangman()
