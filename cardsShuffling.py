import random

cards = ["jack", "queen", "king"]

def main():
    card = random.shuffle(cards)

    for card in cards:
        print(card)


main()
