# Number-Guessing-Game

A simple number guessing game for the terminal, written in Python.
The computer picks a random number and you have to guess it.
Your score is saved in a small SQLite database.
The game is in German.

## Features
- Picks a random number between 0 and 100
- Tells you if the number is higher or lower
- Counts your attempts
- Catches wrong inputs like letters
- Saves your name and attempts in a SQLite database
- Shows a highscore list after each game

## How to run
```bash
git clone https://github.com/krausdaniel24-ops/Number-Guessing-Game.git
cd Number-Guessing-Game
python guessing_game.py
```

## Example
```
--- Willkommen zu dem Zahlen-Erraten-Spiel! ---
Geben sie Ihren Namen ein:Daniel
Geben sie ihre Zahl ein (0 bis 100): 50
Die gesuchte Zahl ist kleiner!
Geben sie ihre Zahl ein (0 bis 100): 30
Die gesuchte Zahl ist größer!
Geben sie ihre Zahl ein (0 bis 100): 42
Sie haben die gesuchte Zahl 42 in 3 Versuchen erraten!
Name: Daniel - Versuche: 3
Name: Jonas - Versuche: 5
```