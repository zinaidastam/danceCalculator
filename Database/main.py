print("\033c")

from functions import *
from data import *

conn = create_connection(dance_db)
print(conn)

# for u in user_initial_data:
#      insert_user(conn, u)

# for s in scores_initial_data:
#      insert_score(conn, s)

# if conn is not None:
#     for pose in poses_initial_data:
#         insert_pose(conn, pose)
#     conn.close()
# else:
#     print("Error: Unable to establish database connection.")

# if conn is not None:
#     for submission in submission_initial_data:
#         insert_submission2(conn, submission_initial_data)
#     conn.close()
# else:
#     print("Error: Unable to establish database connection.")
    

# if conn is not None:
#     delete_user(conn, 'jane123')
#     conn.close()
# else:
#     print("Error: Unable to establish database connection.")

# submission_id_to_delete = 9
# delete_submission(conn, submission_id_to_delete)

 

results = read_user(conn)

print("\n")
for u in results:
    print(u)