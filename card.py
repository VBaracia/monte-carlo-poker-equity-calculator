class Card:
    
    # Initializes a Card object
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank


    # Returns a readable representation of the card
    def __str__(self):
        return f"{self.rank} of {self.suit}"


    # Overrides default equality to compare cards by rank and suit values instead of memory address
    def __eq__(self, other):
        if isinstance(other, Card) == False:
            return False
        if self.rank == other.rank and self.suit == other.suit:
            return True
        else: 
            return False


    # Generates a consistent hash integer based on rank and suit so sets/dicts can bucket identical cards
    def __hash__(self):
        return hash((self.rank, self.suit))