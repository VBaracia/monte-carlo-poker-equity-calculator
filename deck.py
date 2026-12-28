from card import Card
import random

class Deck:
    
    RANKS = ["2","3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
    SUITS = ["Spades", "Diamonds", "Clubs", "Hearts"]


    # Initializes a deck object
    def __init__(self):
        self.cards = []
        for rank in Deck.RANKS:
            for suit in Deck.SUITS:
                self.cards.append(Card(suit, rank))


    # Returns a readable representation of the deck
    def __str__(self):
        completeString = ""
        for card in self.cards:
            cardString = str(card)
            completeString += cardString + "\n"
        return completeString


    # Shuffles the deck
    def shuffle(self):
        random.shuffle(self.cards)


    # Returns one dealt card
    def deal(self):
        return self.cards.pop(0)


    # Resets the deck
    def reset(self):
        tempDeck = Deck()
        self.cards = tempDeck.cards