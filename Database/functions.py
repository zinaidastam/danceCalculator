import sqlite3
from sqlite3 import Error

def create_connection(dance_db):
    conn = None
    try:
        conn = sqlite3.connect(dance_db)
        print(sqlite3.version)
    except Error as e:
        print(e)

    return conn

def insert_user(conn, user):
    print(user)
    sql = """INSERT INTO Users(Username, Password, Email, Name) VALUES (?, ?, ?, ?);"""
    c = conn.cursor()
    try:
        c.execute(sql, user)
        conn.commit()
    except Error as e:
        print(e)

def insert_score(conn, score):
    print(score)
    sql = """INSERT INTO Scores(OverallScore, ImprovementScore) VALUES (?, ?);"""
    c = conn.cursor()
    try:
        c.execute(sql, score)
        conn.commit()
    except Error as e:
        print(e)

def insert_pose(conn, pose):
    print(pose)
    sql = """INSERT INTO Poses(PoseName, DanceStyle, Difficulty) VALUES (?, ?, ?);"""
    c = conn.cursor()
    try:
        c.execute(sql, pose)
        conn.commit()
    except Error as e:
        print(e)

def insert_submission(conn, submission):
    print(submission)
    sql = """INSERT INTO Submissions(UserID, ScoreID, PoseID, DateTime) 
             VALUES ((SELECT UserID FROM Users WHERE Username = ?), 
                     (SELECT ScoreID FROM Scores WHERE OverallScore = ? AND ImprovementScore = ?),
                     (SELECT PoseID FROM Poses WHERE DanceStyle = ? AND Difficulty = ?),
                     ?);"""
    c = conn.cursor()
    try:
        c.execute(sql, submission)
        conn.commit()
    except Error as e:
        print(e)       
        
def insert_submission2(conn, submission):
    sql = """INSERT INTO Submissions(UserID, ScoreID, PoseID, DateTime) 
             VALUES (?, ?, ?, ?);"""
    c = conn.cursor()
    try:
        c.executemany(sql, submission)
        conn.commit()
        print("Data inserted successfully.")
    except Error as e:
        print("Error occurred:", e)


def read_user(conn):
    sql = """SELECT * FROM Users"""
    c = conn.cursor()
    c.execute(sql)

    return c.fetchall()


def delete_user(conn, username):
    sql = "DELETE FROM Users WHERE Username = ?;"
    cur = conn.cursor()
    try:
        cur.execute(sql, (username,))
        conn.commit()
        print(f"User '{username}' deleted successfully")
    except sqlite3.Error as e:
        print("Error deleting user:", e)


def delete_submission(conn, submission_id):
    sql = "DELETE FROM Submissions WHERE SubmissionID = ?;"
    try:
        c = conn.cursor()
        c.execute(sql, (submission_id,))
        conn.commit()
        print("Submission deleted successfully")
    except Error as e:
        print("Error occurred:", e)