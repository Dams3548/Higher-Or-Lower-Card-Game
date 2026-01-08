from deck import Deck


class HigherOrLower():

    def __init__(self):
        self.deck = Deck()
        self.deck.shuffle()
        self.cur_card = self.deck.get_next_card()
        self.score = 0

    def get_result(self):
        next_card = self.deck.get_next_card()

        #  User has made to the end of the current deck, reshuffle the deck
        if not next_card:
            print("Congratulations, you made it to the end of the deck!")
            print("Reshuffling...")
            self.deck.reset()
            next_card = self.deck.get_next_card()

        # Determine the relationship between the current card and the next card
        if self.cur_card.get_rank() < next_card.get_rank():
            result = "higher"
        else:
            result = "lower"

        self.cur_card = next_card  # Update current card
        return result

    def get_guess(self):  # Gets the current guess from the user
        guess = input("Will the next card be higher or lower? ")
        while guess.lower() not in ["higher", "lower"]:
            guess = input("The guess must be of the form 'higher' or 'lower'. "
                          "Please try again: ")

        return guess.lower()

    # Performs the next step of the game
    # Getting the user's guess and checking the next card
    def next_step(self):
        guess = self.get_guess()
        result = self.get_result()
        return guess == result

    # Updates the user on the state of the game
    def play_game(self):
        print(f"First Card: {self.cur_card}")
        while self.next_step():
            self.score += 1  # Update score
            print(f"\033[92mCORRECT!\033[00m The card was the {self.cur_card}")

        print(f"\033[91mWRONG!\033[00m The card was the {self.cur_card}")
        print(f"Your Score: {self.score}")
        return self.score

    def reset(self):
        self.deck.reset()
        self.cur_card = self.deck.get_next_card()
        self.score = 0
