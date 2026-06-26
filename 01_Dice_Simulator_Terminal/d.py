import random

print('''
      This is a Rolling Dice Simulator.
      You can roll the dice by pressing the 'Enter' key.
      ''')

game = input("Press 'Enter' to roll the dice: ")

number = random.randint(1, 6)

if number == 1:
    print('''
    ---------
    |       |
    |   O   |
    |       |
    ---------
    ''')

elif number == 2:
    print('''
    ---------
    | O     |
    |       |
    |     O |
    ---------
    ''')

elif number == 3:
    print('''
    ---------
    | O     |
    |   O   |
    |     O |
    ---------
    ''')

elif number == 4:
    print('''
    ---------
    | O   O |
    |       |
    | O   O |
    ---------
    ''')

elif number == 5:
    print('''
    ---------
    | O   O |
    |   O   |
    | O   O |
    ---------
    ''')

elif number == 6:
    print('''
    ---------
    | O   O |
    | O   O |
    | O   O |
    ---------
    ''')

else:
    print("Please roll the dice again.")