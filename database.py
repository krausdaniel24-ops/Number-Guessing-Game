import sqlite3

# 1. Connection to the database
conn = sqlite3.connect("highscores.db")

# 2. Cursor connected with the database
cursor = conn.cursor()


#3. Create the table
def init_db():
    """Create the table if it does not exist."""
    # Read the SQL-Command from the file
    with open("database.sql") as file:
        base = file.read()

    # Run the command and save it
    cursor.executescript(base)
    conn.commit()


# 4. Save a score
def save_score(name, count):
    """Save the name and the number of guesses in the database."""
    cursor.execute("INSERT INTO Highscore (UserName, Guesses) VALUES (?, ?)", (name, count))
    # Save the change
    conn.commit()


# 5. Show the best scores
def show_scores():
    """Print all scores, the best score comes first."""
    cursor.execute("SELECT UserName, Guesses FROM Highscore ORDER BY Guesses")
    conn.commit()

    # Get all rows from the database
    scores = cursor.fetchall()

    #Print each player in one line
    for row in scores:
        print("Name:",row[0],"-", "Versuche:",row[1])
