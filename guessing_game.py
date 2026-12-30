"""A simple number guessing game for the terminal."""
import random

from database import init_db, save_score, show_scores

#Create the table if it is missing
init_db()

# Pick a random number between 0 and 100
number = random.randint(0, 100)
print(3*"-","Willkommen zu dem Zahlen-Erraten-Spiel!",3*"-")

# Player-Name input
name = input("Geben sie Ihren Namen ein:")


# Count the attempts
count = 0
while True:

    # Ask for a guess
    try:
        guess = int(input("Geben sie ihre Zahl ein (0 bis 100): ")) 
    except ValueError:
        print("Geben sie bitte eine ganze Zahl ein!")
        continue

    # Add 1 for each guess
    count = count + 1

    # Correct guess, end the game
    if guess == number:
        print("Sie haben die gesuchte Zahl", number, "in", count, "Versuchen erraten!")
        save_score(name, count)
        show_scores()
        break
    
    # Give a hint
    if guess > number:
        print("Die gesuchte Zahl ist kleiner!")

    else:
        print("Die gesuchte Zahl ist größer!")

        