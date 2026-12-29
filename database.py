import sqlite3

# 1. Connection to the database
conn = sqlite3.connect("highscores.db")

# 2. Cursor connected with the database
cursor = conn.cursor()

# 3. Save a score
def save_score(name, guess):
    cursor.execute("INSERT INTO Highscore (UserName, Guesses) VALUES (?, ?)", (name, guess))
    conn.commit()