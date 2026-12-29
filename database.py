import sqlite3

# 1. Connection to the database
conn = sqlite3.connect("highscores.db")

# 2. Cursor connected with the database
cursor = conn.cursor()

# 3. Save a score
def save_score(name, count):
    cursor.execute("INSERT INTO Highscore (UserName, Guesses) VALUES (?, ?)", (name, count))
    conn.commit()


def show_scores():
    cursor.execute("SELECT UserName, Guesses FROM Highscore ORDER BY Guesses")
    conn.commit()

    scores = cursor.fetchall()
    for row in scores:
        print("Name:",row[0],"-", "Versuche:",row[1])
