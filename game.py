from higherOrLower import HigherOrLower


if __name__ == "__main__":
    print("Welcome to Higher Or Lower! Equal cards count as"
          "lower in this edition")
    print("Good luck!")

    game = HigherOrLower()
    highscore = game.play_game()

    # Allows the user to keep playing and tracks highscore for this session
    again = input("Do you want to play again (y/n): ")
    while again.lower() == 'y':
        game.reset()
        score = game.play_game()
        if score > highscore:
            print(f"\033[96mNEW HIGHSCORE\033[00m: {score}")
            highscore = score
        else:
            print(f"Current highscore: {highscore}")

        again = input("Do you want to play again (y/n): ")
