from enum import Enum
from random import shuffle


class Rank(Enum):
    ACE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13


class Suit(Enum):
    HEARTS = 1
    DIAMONDS = 2
    CLUBS = 3
    SPADES = 4


class Card:

    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __repr__(self):
        return self.rank.name + " of " + self.suit.name

    def get_rank(self):
        return self.rank.value


class Deck:

    def __init__(self, jokers=False):
        deck = []
        for suit in Suit:
            for rank in Rank:
                deck.append(Card(suit=suit, rank=rank))

        self.cards = deck
        self.index = 0

    def shuffle(self):
        shuffle(self.cards)

    def get_card(self, index):
        if index >= len(self.cards) or index < 0:
            return None
        return self.cards[index]

    def get_next_card(self):
        res = self.get_card(self.index)
        self.index += 1
        return res

    def reset(self):
        self.shuffle()
        self.index = 0
