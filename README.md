# Higher-Or-Lower-Card-Game
A CLI implementation of the Higher or Lower card game created in Python. The game can be run using game.exe on Windows or running game.py.

### Game specifics
Guessing lower includes cards of equal rank because I'm not a casino so there's no need to rig things in my favour. Guesses are made entering the strings "higher" or "lower", with tolerance for capital letters. Only typing "y" when prompted will start a new game in the current execution environmment, anything else will stop execution.

### Design choices
Suits and Rank are represented using ENUMS because it means the names tied to them have constant integer assignments allowing them to easily be compared, which is important for a game like higher or lower. The Deck class in it's own file for modularity and separation of concerns, but the Card class and enums are included in the Deck file as they are simples classes and this is a small project that doesn't need to be over-engineered. I decided to let the user replay the game in the same execution environment because this game can end rather quickly at no fault of the user so needing to rerun the game every time would be tedious.
