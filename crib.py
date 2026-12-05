# Cribs in Python
import random
# TODO
# 1. 52 card deck
class Card:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value
    def show(self):
        print( f"{self.value} {self.suit}")

class Deck:
    def __init__(self):
        self.cards = []
        self.build()
    
    def build(self):
        for s in ["Spades", "Hearts", "Clubs", "Diamonds"]:
            for v in range(1, 14):
                self.cards.append(Card(s, v))
    def show(self):
        for c in self.cards:
            c.show()
    
    def shuffle(self):
        random.shuffle(self.cards)
    
    def drawCard(self):
        return self.cards.pop()

# 2. Decide who is dealer
# 3. Deal 6 cards to 2 players
class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
    
    def draw(self, deck):
        self.hand.append(deck.drawCard())
        return self
    
    def showHand(self):
        for card in self.hand:
            card.show()

deck = Deck()
deck.shuffle()

player = Player("Bob")
player.draw(deck)
player.showHand()
# 4. Each player chooses 2 cards to discard to crib
# 5. Pick a random starter card (if Jack immedietly get 2 points)
# 6. Start Pegging each other
# 7. Create a counting algorithm
# 8. Count points and keep track of points, winner is first to get 121
# 9. Switch dealer and repeat