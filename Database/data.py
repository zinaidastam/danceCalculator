print("\033c")

import sqlite3

dance_db = r"Database\dance.db"

conn = sqlite3.connect(dance_db)

c = conn.cursor()

create_user_table = """CREATE TABLE IF NOT EXISTS Users(
                         UserID integer PRIMARY KEY AUTOINCREMENT,
                         Username varchar(30),
                         Password varchar(30),
                         Email varchar(50),
                         Name varchar(30)
                         );"""


create_scores_table = """CREATE TABLE IF NOT EXISTS Scores(
                         ScoreID integer PRIMARY KEY AUTOINCREMENT,
                         OverallScore float,
                         ImprovementScore float
                         );"""

create_poses_table = """CREATE TABLE IF NOT EXISTS Poses(
                         PoseID integer PRIMARY KEY AUTOINCREMENT,
                         PoseName varchar(30),
                         DanceStyle varchar(30),
                         Difficulty varchar(15)
                         );"""


create_submissions_table = """CREATE TABLE IF NOT EXISTS Submissions(
                         SubmissionID integer PRIMARY KEY AUTOINCREMENT,
                         UserID integer,
                         ScoreID integer,
                         PoseID integer,
                         DateTime datetime,
                         FOREIGN KEY (UserID) REFERENCES Users(UserID),
                         FOREIGN KEY (ScoreID) REFERENCES Scores(ScoreID),
                         FOREIGN KEY (PoseID) REFERENCES Poses(PoseID)
                         );"""

create_pose_score_table = """CREATE TABLE IF NOT EXISTS PoseScores(
                         SubmissionID integer PRIMARY KEY,
                         PoseID integer,
                         ScoreID integer,
                         FOREIGN KEY (SubmissionID) REFERENCES Submissions(SumbissionID),
                         FOREIGN KEY (PoseID) REFERENCES Poses(PoseID),
                         FOREIGN KEY (ScoreID) REFERENCES Scores(ScoreID)
                         );"""

user_initial_data = [("dahliahy", "password", "dahlia@gmail.com", "Dahlia H"),
                      ("jane123", "notpassword", "jane@outlook.com", "Jane Y"),
                      ("max81", "lovedance", "max@yahoo.com", "Max L")]

scores_initial_data = [(89.3, 10.0),
                      (62.5, 3.2),
                      (78.0, 2.6)]

poses_initial_data =[("Arabesque", "Ballet", "Medium"),
                     ("Retire", "Ballet", "Medium"),
                     ("Jazz fourth", "Modern", "Easy")]

submission_initial_data = [( 1, 1, 1, '2024-01-20 09:00:00'),
                           (1, 2, 2, '2024-01-20 09:30:02'),
                           (1, 3, 3, '2024-02-05 11:21:40')]

pose_score_initial_data = [1, 1, 1]



c.execute(create_user_table)
c.execute(create_scores_table)
c.execute(create_poses_table)
c.execute(create_submissions_table)
c.execute(create_pose_score_table)

conn.close()