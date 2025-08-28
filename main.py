debug = input("debug?")
import random
perm_deck = [
    {"name": "Ace of Hearts", "value": 11},
    {"name": "2 of Hearts", "value": 2},
    {"name": "3 of Hearts", "value": 3},
    {"name": "4 of Hearts", "value": 4},
    {"name": "5 of Hearts", "value": 5},
    {"name": "6 of Hearts", "value": 6},
    {"name": "7 of Hearts", "value": 7},
    {"name": "8 of Hearts", "value": 8},
    {"name": "9 of Hearts", "value": 9},
    {"name": "10 of Hearts", "value": 10},
    {"name": "Jack of Hearts", "value": 10},
    {"name": "Queen of Hearts", "value": 10},
    {"name": "King of Hearts", "value": 10},

    {"name": "Ace of Diamonds", "value": 11},
    {"name": "2 of Diamonds", "value": 2},
    {"name": "3 of Diamonds", "value": 3},
    {"name": "4 of Diamonds", "value": 4},
    {"name": "5 of Diamonds", "value": 5},
    {"name": "6 of Diamonds", "value": 6},
    {"name": "7 of Diamonds", "value": 7},
    {"name": "8 of Diamonds", "value": 8},
    {"name": "9 of Diamonds", "value": 9},
    {"name": "10 of Diamonds", "value": 10},
    {"name": "Jack of Diamonds", "value": 10},
    {"name": "Queen of Diamonds", "value": 10},
    {"name": "King of Diamonds", "value": 10},

    {"name": "Ace of Clubs", "value": 11},
    {"name": "2 of Clubs", "value": 2},
    {"name": "3 of Clubs", "value": 3},
    {"name": "4 of Clubs", "value": 4},
    {"name": "5 of Clubs", "value": 5},
    {"name": "6 of Clubs", "value": 6},
    {"name": "7 of Clubs", "value": 7},
    {"name": "8 of Clubs", "value": 8},
    {"name": "9 of Clubs", "value": 9},
    {"name": "10 of Clubs", "value": 10},
    {"name": "Jack of Clubs", "value": 10},
    {"name": "Queen of Clubs", "value": 10},
    {"name": "King of Clubs", "value": 10},

    {"name": "Ace of Spades", "value": 11},
    {"name": "2 of Spades", "value": 2},
    {"name": "3 of Spades", "value": 3},
    {"name": "4 of Spades", "value": 4},
    {"name": "5 of Spades", "value": 5},
    {"name": "6 of Spades", "value": 6},
    {"name": "7 of Spades", "value": 7},
    {"name": "8 of Spades", "value": 8},
    {"name": "9 of Spades", "value": 9},
    {"name": "10 of Spades", "value": 10},
    {"name": "Jack of Spades", "value": 10},
    {"name": "Queen of Spades", "value": 10},
    {"name": "King of Spades", "value": 10},
]
deck= perm_deck

#player's first card
Pcard1 = random.choice(deck)
deck.remove(Pcard1)
print(f"Your first card is {Pcard1["name"]}")

#dealer's first card
Dcard1 = random.choice(deck)
deck.remove(Dcard1)
print(f"The dealer's first card is {Dcard1["name"]}")

#player's second card
deck= perm_deck
Pcard2 = random.choice(deck)
deck.remove(Pcard2)
print(f"Your second card is {Pcard2["name"]}")

#dealer's second card
deck= perm_deck
Dcard2 = random.choice(deck)
deck.remove(Dcard2)
print("")
print("The dealer has drawn his second card.")
#actions
print("Select action.")
print("")
print("1: Hit")
print("2: Draw")
print("3: View cards")
action = input()
if action == 3:
    print(f"Your first card is {Pcard1["name"]}")
    print(f"The dealer's first card is {Dcard1["name"]}")
    print(f"Your second card is {Pcard2["name"]}")
    print("The dealer has drawn his second card.")