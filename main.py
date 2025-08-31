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
pcard1 = random.choice(deck)
deck.remove(pcard1)
print(f"Your first card is {pcard1["name"]}")

#dealer's first card
dcard1 = random.choice(deck)
deck.remove(dcard1)
print(f"The dealer's first card is {dcard1["name"]}")

#player's second card
deck= perm_deck
pcard2 = random.choice(deck)
deck.remove(pcard2)
print(f"Your second card is {pcard2["name"]}")

#dealer's second card
deck= perm_deck
dcard2 = random.choice(deck)
deck.remove(dcard2)
print("")
print("The dealer has drawn his second card.")
#points
dpoints = dcard1["value"] + dcard2["value"]
ppoints = pcard1["value"] + pcard2["value"]
#actions
print("Select action.")
print("")
print("1: Hit")
print("2: Draw")
print("3: View cards")
action = input()
if action == 3:
    print(f"Your first card is {pcard1["name"]}")
    print(f"The dealer's first card is {dcard1["name"]}")
    print(f"Your second card is {pcard2["name"]}")
    print("The dealer has drawn his second card.")
elif action == 2:
    if dpoints > ppoints:
        print(f"You lost! The dealer won with {dpoints}!")
    elif ppoints >= dpoints:
        if dpoints < 18:
            dcardplus = random.choice(deck)
            deck.remove(dcardplus)
            dpoints += dcardplus["value"]
            if ppoints > dpoints:
                print(f"You won! You won with {ppoints}, the dealer had {dpoints}!")
            else:
                print(f"You lost! The dealer won with {ppoints}, the dealer has {dpoints}.")
        else:
            print(f"You won! You won with {ppoints}, the dealer had {dpoints}!")