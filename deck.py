from card import Card
import random

class Deck:
    
    ranks = ["2","3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
    suits = ["Spades", "Diamonds", "Clubs", "Hearts"]

    # Initializes a deck object
    def __init__(self):
        self.deck = []
        for rank in Deck.ranks:
            for suit in Deck.suits:
                self.deck.append(Card(suit, rank))

    # Returns a readable representation of the deck
    def __str__(self):
        completeString = ""
        for card in self.deck:
            cardString = str(card)
            completeString += cardString + "\n"
        return completeString

    # Shuffles the deck
    def shuffle(self):
        random.shuffle(self.deck)

    # Returns one dealt card
    def deal(self):
        return self.deck.pop(0)

    # Resets the deck
    def reset(self):
        tempDeck = Deck()
        self.deck = tempDeck.deck