import random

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