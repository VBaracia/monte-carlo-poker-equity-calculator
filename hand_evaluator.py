from hand import Hand
from community_cards import CommunityCards
from deck import Deck
from card import Card

class HandEvaluator:
    
    # Initializes hand evaluator
    # Creates a list of community cards and cards in hand
    # Also creates two dictionaries: one for counting the ranks, and one for counting suits
    def __init__(self, hand, communityCards):
        self.cards = []
        self.cards.extend(communityCards.communityCards)
        self.cards.extend(hand.hand)
        # Creates a dictionary with all ranks starting at a value of 0
        self.rankCounts = dict.fromkeys(Deck.ranks, 0)
        self.suitCounts = dict.fromkeys(Deck.suits, 0)


    # Counts the ranks of the cards
    def countRanks(self, cards):
        self.rankCounts = dict.fromkeys(Deck.ranks, 0)
        for i in range(len(cards)):
            rank = cards[i].rank
            self.rankCounts[rank] += 1


    # Counts the suits of the cards
    def countSuits(self):
        self.suitCounts = dict.fromkeys(Deck.suits, 0)
        for i in range(len(self.cards)):
            suit = self.cards[i].suit
            self.suitCounts[suit] += 1


    # Checks if there is a Straight
    # If there is, returns the index of the high card of the straight
    def checkStraight(self, cards):
        self.countRanks(cards)
        count = 1
        straightList = []
        # Makes a list of the indexes of the ranks in the cards being evaluated
        for key, value in self.rankCounts.items():
            if value >= 1:
                index = Deck.ranks.index(key)
                straightList.append(index)
        straightList.sort()
        highCardOfStraight = None
        for i in range(0, len(straightList) - 1):
            if straightList[i+1] == straightList[i] + 1:
                count += 1
            elif straightList[i+1] != straightList[i] + 1:
                count = 1
            if count >= 5:
                highCardOfStraight = straightList[i + 1]
        if highCardOfStraight is not None:
            return highCardOfStraight
        # Check for A-2-3-4-5 straight
        if 0 in straightList and 1 in straightList and 2 in straightList and 3 in straightList and 12 in straightList:
            return 3
        return None


    # Checks if there is a Flush
    # If there is, returns a list of the indexes of the top 5 flush cards
    def checkFlush(self):
        self.countSuits()
        flushSuit = None
        for key, value in self.suitCounts.items():
            if value >= 5:
                flushSuit = key
        flushCards = []
        for i in range(len(self.cards)):
            if self.cards[i].suit == flushSuit:
                flushCards.append(self.cards[i])
        for i in range(len(flushCards)):
            flushCards[i] = Deck.ranks.index(flushCards[i].rank)
        flushCards.sort()
        finalFlushCards = []
        if len(flushCards) != 0:
            j = len(flushCards) - 1
            while len(finalFlushCards) < 5:
                finalFlushCards.append(flushCards[j])
                j -= 1
        return finalFlushCards
        

    # Checks if there is a Straight Flush
    # If there is, returns the index of the high card of the straight flush
    def checkStraightFlush(self):
        flushCards = self.checkFlush()
        straightFlushSuit = None
        if flushCards != []:
            for key, value in self.suitCounts.items():
                if value >= 5:
                    straightFlushSuit = key
            straightFlushCards = []
            for i in range(len(self.cards)):
                if self.cards[i].suit == straightFlushSuit:
                    straightFlushCards.append(self.cards[i])
            highStraightCard = self.checkStraight(straightFlushCards)
            if highStraightCard is not None:
                return highStraightCard
        return None
    

    # Checks if there is a Royal Flush
    # If there is, returns true
    def checkRoyalFlush(self):
        highCardOfStraightFlush = self.checkStraightFlush()
        if highCardOfStraightFlush is not None and Deck.ranks[highCardOfStraightFlush] == "Ace":
            return True
        return False


    # Checks if there is a Four of a Kind
    # If there is, returns the indexes of four of a kind and kicker
    def checkFourOfAKind(self):
        self.countRanks(self.cards)
        fourCards = None
        kicker = None
        fourCardsIndex = None
        kickerIndex = None
        for key, value in self.rankCounts.items():
            if value == 4:
                fourCards = key
            if value >= 1 and value < 4:
                kicker = key
        if fourCards is not None and kicker is not None:
            fourCardsIndex = Deck.ranks.index(fourCards)
            kickerIndex = Deck.ranks.index(kicker)
        return fourCardsIndex, kickerIndex


    # Checks if there is a Full House
    # If there is, returns the indexes of the highest set and highest pair
    def checkFullHouse(self):
        self.countRanks(self.cards)
        tripKey = None
        twoKey = None
        tripKeyIndex = None
        twoKeyIndex = None
        for key, value in self.rankCounts.items():
            if value == 3:
                tripKey = key
        for key, value in self.rankCounts.items():
            if value >= 2 and key != tripKey:
                twoKey = key
        if tripKey is not None and twoKey is not None:
            tripKeyIndex = Deck.ranks.index(tripKey)
            twoKeyIndex = Deck.ranks.index(twoKey)
        return tripKeyIndex, twoKeyIndex

   
    # Checks if there is Three of a Kind
    # If there is, returns the indexes of the three of a kind, first kicker, and second kicker
    def checkThreeOfAKind(self):
        self.countRanks(self.cards)
        threeCards = None
        firstKicker = None
        secondKicker = None
        threeCardsIndex = None
        firstKickerIndex = None
        secondKickerIndex = None
        for key, value in self.rankCounts.items():
            if value == 3:
                threeCards = key
            if value >= 1 and value < 3:
                    firstKicker = key
        for key, value in self.rankCounts.items():
            if value >=1 and value < 3 and key != firstKicker:
                secondKicker = key
        if threeCards is not None and firstKicker is not None and secondKicker is not None:
            threeCardsIndex = Deck.ranks.index(threeCards)
            firstKickerIndex = Deck.ranks.index(firstKicker)
            secondKickerIndex = Deck.ranks.index(secondKicker)
        return threeCardsIndex, firstKickerIndex, secondKickerIndex


    # Checks if there is Two Pair
    # If there is, returns the indexes of the first pair, second pair, and kicker
    def checkTwoPair(self):
        self.countRanks(self.cards)
        firstPair = None
        secondPair = None
        kicker = None
        firstPairIndex = None
        secondPairIndex = None
        kickerIndex = None
        for key, value in self.rankCounts.items():
            if value == 2:
                firstPair = key
        for key, value in self.rankCounts.items():
            if value == 2 and key != firstPair:
                secondPair = key
        for key, value in self.rankCounts.items():
            if value == 1:
                kicker = key
        if firstPair is not None and secondPair is not None and kicker is not None:
            firstPairIndex = Deck.ranks.index(firstPair)
            secondPairIndex = Deck.ranks.index(secondPair)
            kickerIndex = Deck.ranks.index(kicker)
        return firstPairIndex, secondPairIndex, kickerIndex


    # Checks if there is One Pair
    # If there is, returns the indexes of the pair, first kicker, second kicker, and third kicker
    def checkOnePair(self):
        self.countRanks(self.cards)
        pair = None
        firstKicker = None
        secondKicker = None
        thirdKicker = None
        pairIndex = None
        firstKickerIndex = None
        secondKickerIndex = None
        thirdKickerIndex = None
        for key, value in self.rankCounts.items():
            if value == 2:
                pair = key
            if value == 1:
                firstKicker = key
        for key, value in self.rankCounts.items():
            if value == 1 and key != firstKicker:
                secondKicker = key
        for key, value in self.rankCounts.items(): 
            if value == 1 and key != firstKicker and key != secondKicker:
                thirdKicker = key
        if pair is not None and firstKicker is not None and secondKicker is not None and thirdKicker is not None:
            pairIndex = Deck.ranks.index(pair)
            firstKickerIndex = Deck.ranks.index(firstKicker)
            secondKickerIndex = Deck.ranks.index(secondKicker)
            thirdKickerIndex = Deck.ranks.index(thirdKicker)
        return pairIndex, firstKickerIndex, secondKickerIndex, thirdKickerIndex


    # Checks what the High Card is
    # If there is, returns a list of the indexes of the top 5 high cards
    def checkHighCard(self):
        self.countRanks(self.cards)
        highCardList = []
        for key, value in self.rankCounts.items():
            if value == 1:
                index = Deck.ranks.index(key)
                highCardList.append(index)
        finalHighCardList = []
        if len(highCardList) != 0:
            j = len(highCardList) - 1
            while len(finalHighCardList) < 5:
                finalHighCardList.append(highCardList[j])
                j -= 1
        return finalHighCardList


    # Method to identify what the hand is, and display it
    def evaluateHand(self):
        if self.checkRoyalFlush() == True:
            return "Royal Flush"

        highCardOfStraightFlush = self.checkStraightFlush()
        if highCardOfStraightFlush is not None:
            return f"Straight Flush: {Deck.ranks[highCardOfStraightFlush]}-High"
        
        fourCards, kicker = self.checkFourOfAKind()
        if fourCards is not None:
            return f"Four of a Kind: {Deck.ranks[fourCards]}s, {Deck.ranks[kicker]} Kicker"
        
        tripKey, twoKey = self.checkFullHouse()
        if tripKey is not None and twoKey is not None:
            return f"Full House: {Deck.ranks[tripKey]}s full of {Deck.ranks[twoKey]}s"
        
        flush = self.checkFlush()
        if flush != []:
            for i in range(len(flush)):
                flush[i] = (Deck.ranks[flush[i]])
            return f"Flush: {flush}"
        
        highCardOfStraight = self.checkStraight(self.cards)
        if highCardOfStraight is not None:
            return f"Straight: {Deck.ranks[highCardOfStraight]}-High"
        
        threeCards, firstKicker, secondKicker = self.checkThreeOfAKind()
        if threeCards is not None:
            return f"Three of a Kind: {Deck.ranks[threeCards]}s, {Deck.ranks[firstKicker]} and {Deck.ranks[secondKicker]} Kickers"
        
        firstPair, secondPair, kicker = self.checkTwoPair()
        if firstPair is not None and secondPair is not None:
            return f"Two Pair: {Deck.ranks[firstPair]}s and {Deck.ranks[secondPair]}s, {Deck.ranks[kicker]} Kicker"
        
        pair, firstKicker, secondKicker, thirdKicker = self.checkOnePair()
        if pair is not None:
            return f"One Pair: {Deck.ranks[pair]}s, {Deck.ranks[firstKicker]}, {Deck.ranks[secondKicker]}, {Deck.ranks[thirdKicker]} Kickers"
        
        highCards = self.checkHighCard()
        if highCards != []:
            for i in range(len(highCards)):
                highCards[i] = (Deck.ranks[highCards[i]])
            return f"High Card: {highCards}"


    #Method to identify the strength of the hand in a numerical value: 1 is weakest, 10 is strongest
    def strengthOfHand(self):
        if self.checkRoyalFlush() == True:
            return 10

        highCardOfStraightFlush = self.checkStraightFlush()
        if highCardOfStraightFlush is not None:
            return 9
        
        fourCards, kicker = self.checkFourOfAKind()
        if fourCards is not None:
            return 8
        
        tripKey, twoKey = self.checkFullHouse()
        if tripKey is not None and twoKey is not None:
            return 7
        
        flush = self.checkFlush()
        if flush != []:
            return 6
        
        highCardOfStraight = self.checkStraight(self.cards)
        if highCardOfStraight is not None:
            return 5
        
        threeCards, firstKicker, secondKicker = self.checkThreeOfAKind()
        if threeCards is not None:
            return 4
        
        firstPair, secondPair, kicker = self.checkTwoPair()
        if firstPair is not None and secondPair is not None:
            return 3
        
        pair, firstKicker, secondKicker, thirdKicker = self.checkOnePair()
        if pair is not None:
            return 2
        
        highCards = self.checkHighCard()
        if highCards != []:
            return 1


    # Method to compare two hands, and returns who the winner is
    def compareHands(self, evaluator2):
        hand1Strength = self.strengthOfHand()
        hand2Strength = evaluator2.strengthOfHand()

        # If hand1 beats hand2
        if hand1Strength > hand2Strength:
            return "Hand 1 wins"
        
        # If they have the same type of hand, i.e. both have a flush
        elif hand1Strength == hand2Strength:

            # If they both have a straight flush
            if hand1Strength == 9:
                highCardOfStraightFlush1 = self.checkStraightFlush()
                highCardOfStraightFlush2 = evaluator2.checkStraightFlush()
                # Checks if hand1 has a higher straight flush
                if highCardOfStraightFlush1 > highCardOfStraightFlush2:
                    return "Hand 1 wins"
                # If they both have the same straight flush, it's a tie
                elif highCardOfStraightFlush1 == highCardOfStraightFlush2:
                    return "Tie"
                # Otherwise hand 2 wins
                else:
                    return "Hand 2 wins"
                
            # If they both have four of a kind
            elif hand1Strength == 8:
                fourCards1, kicker1 = self.checkFourOfAKind()
                fourCards2, kicker2 = evaluator2.checkFourOfAKind()
                # Checks if hand1 has a better four of a kind
                if fourCards1 > fourCards2:
                    return "Hand 1 wins"
                # If they both have the same four of a kind, checks if hand1 has a better kicker
                elif fourCards1 == fourCards2 and kicker1 > kicker2:
                    return "Hand 1 wins"
                # If they both have the same four of a kind and kicker, it's a tie
                elif fourCards1 == fourCards2 and kicker1 == kicker2:
                    return "Tie"
                # Otherwise hand2 wins
                else:
                    return "Hand 2 wins"

            # If they both have a full House
            elif hand1Strength == 7:
                tripKey1, twoKey1 = self.checkFullHouse()
                tripKey2, twoKey2 = evaluator2.checkFullHouse()
                # Checks if hand1 has a better set for the full house
                if tripKey1 > tripKey2:
                    return "Hand 1 wins"
                # If they have the same set, checks if hand1 has a better pair
                elif tripKey1 == tripKey2 and twoKey1 > twoKey2:
                    return "Hand 1 wins"
                # If they have the same full house, it's a tie
                elif tripKey1 == tripKey2 and twoKey1 == twoKey2:
                    return "Tie"
                # Otherwise hand2 wins
                else:
                    return "Hand 2 wins"
            
            # If they both have a flush
            elif hand1Strength == 6:
                flush1 = self.checkFlush()
                flush2 = evaluator2.checkFlush()
                for i in range(len(flush1)):
                    # Compare each card from highest to lowest
                    # Hand 1 wins if the first difference favors hand 1
                    if flush1[i] > flush2[i]:
                        return "Hand 1 wins"
                    # Hand 2 wins if the first difference favors hand 2
                    if flush1[i] < flush2[i]:
                        return "Hand 2 wins"
                # Otherwise it's a tie
                else:
                    return "Tie"
                
            # If they both have a straight
            elif hand1Strength == 5:
                highCardOfStraight1 = self.checkStraight(self.cards)
                highCardOfStraight2 = evaluator2.checkStraight(evaluator2.cards)
                # Checks if hand1 has a higher end of the straight
                if highCardOfStraight1 > highCardOfStraight2:
                    return "Hand 1 wins"
                # Checks to see if they have the same high card of the straight
                if highCardOfStraight1 == highCardOfStraight2:
                    return "Tie"
                # Otherwise hand2 wins
                else:
                    return "Hand 2 wins"
                
            # If they both have three of a kind
            elif hand1Strength == 4:
                threeCards1, firstKicker1, secondKicker1 = self.checkThreeOfAKind()
                threeCards2, firstKicker2, secondKicker2 = evaluator2.checkThreeOfAKind()
                # Checks to see if hand1 has the better three of a kind
                if threeCards1 > threeCards2:
                    return "Hand 1 wins"
                # If three of a kind is the same, checks to see if hand1 has a better first kicker
                elif threeCards1 == threeCards2 and firstKicker1 > firstKicker2:
                    return "Hand 1 wins"
                # If three of a kind and first kicker are the same, checks to see if hand1 has a better second kicker
                elif threeCards1 == threeCards2 and firstKicker1 == firstKicker2 and secondKicker1 > secondKicker2:
                    return "Hand 1 wins"
                # If all are the same, it's a tie
                elif threeCards1 == threeCards2 and firstKicker1 == firstKicker2 and secondKicker1 == secondKicker2:
                    return "Tie"
                # Otherwise hand2 wins
                else:
                    return "Hand 2 wins"
                
            # If they both have two pair
            elif hand1Strength == 3:
                firstPair1, secondPair1, kicker1 = self.checkTwoPair()
                firstPair2, secondPair2, kicker2 = evaluator2.checkTwoPair()
                # Checks if hand1's first pair is better
                if firstPair1 > firstPair2:
                    return "Hand 1 wins"
                # If first pair is the same, checks if hand2's second pair is better
                elif firstPair1 == firstPair2 and secondPair1 > secondPair2:
                    return "Hand 1 wins"
                # If first pair and second pair are the same, checks kicker
                elif firstPair1 == firstPair2 and secondPair1 == secondPair2 and kicker1 > kicker2:
                    return "Hand 1 wins"
                # If all are the same, it's a tie
                elif firstPair1 == firstPair2 and secondPair1 == secondPair2 and kicker1 == kicker2:
                    return "Tie"
                # Otherwise hand2 wins
                else:
                    return "Hand 2 wins"
                
            # If they both have one pair
            elif hand1Strength == 2:
                pair1, firstKicker1, secondKicker1, thirdKicker1 = self.checkOnePair()
                pair2, firstKicker2, secondKicker2, thirdKicker2 = evaluator2.checkOnePair()
                # Checks if hand1 has higher pair
                if pair1 > pair2:
                    return "Hand 1 wins"
                # If the pair is the same, checks if hand1 has higher first kicker
                elif pair1 == pair2 and firstKicker1 > firstKicker2:
                    return "Hand 1 wins"
                # If pair and first kicker are the same, checks if hand1 has higher second kicker
                elif pair1 == pair2 and firstKicker1 == firstKicker2 and secondKicker1 > secondKicker2:
                    return "Hand 1 wins"
                # If pair, first kicker, and second kicker are the same, checks if hand1 has higher third kicker
                elif pair1 == pair2 and firstKicker1 == firstKicker2 and secondKicker1 == secondKicker2 and thirdKicker1 > thirdKicker2:
                    return "Hand 1 wins"
                # If all are the same, it's a tie
                elif pair1 == pair2 and firstKicker1 == firstKicker2 and secondKicker1 == secondKicker2 and thirdKicker1 == thirdKicker2:
                    return "Tie"
                # Otherwise, hand2 wins
                else:
                    return "Hand 2 wins"
            
            # If they both have high card
            elif hand1Strength == 1:
                highCards1 = self.checkHighCard()
                highCards2 = evaluator2.checkHighCard()
                for i in range(len(highCards1)):
                    # Compare each card from highest to lowest
                    # Hand 1 wins if the first difference favors hand 1
                    if highCards1[i] > highCards2[i]:
                        return "Hand 1 wins"
                    # Hand 2 wins if the first difference favors hand 2
                    if highCards1[i] < highCards2[i]:
                        return "Hand 2 wins"
                else: 
                    return "Tie"
        else:
            return "Hand 2 wins"