import sqlite3

conn = sqlite3.connect("highscores.db")
cursor = conn.cursor()

def init_db():
    with open("database.sql") as file:
        base = file.read()
    cursor.executescript(base)
    conn.commit()

init_db()

def save_score():
    cursor.execute("INSERT INTO Highscore (UserName, Guesses) VALUES (?, ?)", (name, guesses))