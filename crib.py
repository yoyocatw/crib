# Cribs in Python
import random
# TODO
# 1. 52 card deck ✓
# 2. Decide who is dealer 
# 3. Deal 6 cards to 2 players ✓
# 4. Each player chooses 2 cards to discard to crib 
# 5. Pick a random starter card (if Jack immedietly get 2 points)
# 6. Start Pegging each other
# 7. Create a counting algorithm
# 8. Count points and keep track of points, winner is first to get 121
# 9. Switch dealer and repeat
class Card:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value
    def show(self):
        return f"{self.value} {self.suit}"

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

class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.score = 0
    
    def draw(self, deck):
        self.hand.append(deck.drawCard())
        return self
    
    def showHand(self):
        for index, card in enumerate(self.hand, start=1):
            print(f"{index}. {card.show()}")

player_input = input("What is your name: ")
player_one = Player(player_input)
computer = Player("computer")
print(f"{player_input} VS computer\n")


while player_one.score < 121 and computer.score < 121:
    crib = []
    deck = Deck()
    deck.shuffle()
    player_one.hand = []
    computer.hand = []

    for _ in range(6):
        player_one.draw(deck)
        computer.draw(deck)

    player_one.showHand()

    discard_card = input("\nPick 2 cards to discard (e.g. 2 5): ")
    first_card, second_card = map(int, discard_card.split())
    
    crib.append(player_one.hand[first_card - 1])
    crib.append(player_one.hand[second_card - 1])

    player_one.hand.remove(player_one.hand[first_card - 1])
    player_one.hand.remove(player_one.hand[second_card - 1])

    player_one.showHand()
    player_one.score += 121

