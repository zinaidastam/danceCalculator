from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from sqlite3 import Error
from werkzeug.utils import secure_filename
import re
import os
import tensorflow as tf
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
import cv2
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'my_secret_key' #sets a secret key for cryptographic operations like session management

dance_db = r"C:\Users\znsta\OneDrive - University of Surrey\Projects\DANCE_CALCULATOR_APP\Database\dance.db"

def create_connection(): #function for establishing conection to database
    conn = None #initialise connection variable
    try:
        conn = sqlite3.connect(dance_db) #attempts to connect to database using path
        print(sqlite3.version) #prints sqlite library
    except Error as e:
        print(e) #prints any errors
    return conn #returns database connection object

def insert_user(conn, user): #function for inserting new users
    print(user)
    sql = """INSERT INTO Users(Username, Password, Email, Name) VALUES (?, ?, ?, ?);"""
    try:
        c = conn.cursor() #creates a cursor object to execute SQL commands within the database connection.
        conn.commit() #commits the transaction to save changes to the database
    except sqlite3.Error as e:
        print(e) 

def insert_user_if_not_exists(email, username, password, nickname): #function for inserting new user if email/username isnt taken
    try:
        #connect to the SQLite database
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        #check if username or email already exists
        c.execute("SELECT * FROM Users WHERE username = ? OR email = ?", (username, email))
        existing_user = c.fetchone() #fetches the first row of the query 
        if existing_user:
            print("Username or email already exists!")
            return False
        #insert user information into the users table
        c.execute("INSERT INTO Users (email, username, password, name) VALUES (?, ?, ?, ?)",
                       (email, username, password, nickname))
        #commit changes and close the connection
        conn.commit()
        conn.close()
        print("User inserted successfully!")
        return True 
    except sqlite3.Error as e:
        print("Error inserting user:", e)
        return False 
    
def check_user_exists(username): #function checks if username exists
    try:
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        # sql for checking if username exists
        c.execute("SELECT * FROM Users WHERE username = ?", (username,))
        existing_user = c.fetchone()
        conn.commit() 
        conn.close
        if existing_user:
            return True
    except sqlite3.Error as e:
        print("Error checking username:", e)
        return False
    
def check_username_password_match(username, password): #function for checking if usernsame and password match
    try:
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        #checks if username entered matches the password entered
        c.execute("SELECT * FROM Users WHERE username = ? AND password = ?", (username, password))
        matching_user = c.fetchone()
        conn.commit() #
        conn.close()
        if matching_user:
            return True #if user matches, return true
        else:
            return False #if not return false
    except sqlite3.Error as e:
        print("Error checking username and password:", e)
        return False
    
def get_nickname(username, password): # function for finding users name
       try:
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        c.execute("SELECT nickname FROM Users WHERE username = ? AND password = ?", (username, password))
        user_nickname = c.fetchone()  #fetches the first matching user
        conn.commit() 
        conn.close()
        if user_nickname:
            return user_nickname[3]  #return the 3rd column (nickname)
        else:
            return None
       except sqlite3.Error as e:
           return e  
       
def get_user_info(user_id): #function for fetching all user info
    try:
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        c.execute("SELECT Name, Email, Username FROM Users WHERE UserID = ?", (user_id))
        user_info = c.fetchone()
        conn.commit() 
        conn.close()
        return user_info
    except sqlite3.Error as e:
        return e

def get_previous_submissions(user_id): #function for fetching all users submissions
    try:
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        c.execute("SELECT PoseName, OverallScore, ImprovementScore, DateTime FROM Submissions WHERE UserID = ?", (user_id,))
        submissions = c.fetchall() #fetches all rows of the query result containing previous submissions.
        conn.commit() 
        conn.close()
        return submissions 
    except sqlite3.Error as e:
        return e

def get_user_id(username): #function for fetching user's ID
    try:
        conn = create_connection()
        c = conn.cursor()
        c.execute("SELECT UserID FROM Users WHERE Username = ?", (username))
        user_id = c.fetchone()
        conn.commit() 
        conn.close()
        if user_id:
            return user_id[0]  #returning the user ID if found
        else:
            return None  #returning None if user ID not found
    except sqlite3.Error as e:
        print("Error getting user:", e)
    


def insert_scores_and_submissions(conn, user_id, pose_id, overall_score, improvement_score): #function for inserting user score
    try:
        conn = create_connection()
        c = conn.cursor()
        #insert scores into Scores table
        c.execute("INSERT INTO Scores (OverallScore, ImprovementScore) VALUES (?, ?);", (overall_score, improvement_score))
        conn.commit()        
        #retrieve the scoreID of the newly inserted scores
        c.execute("SELECT last_insert_rowid();")
        score_id = c.fetchone()[0]
        #insert submission details into Submissions table, associating it with the scoreID, userID, poseID, and current DateTime
        current_datetime = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        c.execute("INSERT INTO Submissions (UserID, ScoreID, PoseID, DateTime) VALUES (?, ?, ?, ?);", (user_id, score_id, pose_id, current_datetime))
        conn.commit()
        conn.close
        print("Scores and submissions inserted successfully")
    except Error as e:
        print("Error inserting scores and submissions:", e)

def delete_user(username): #function for deleting user account
    try:
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        #delete the user account
        c.execute("DELETE FROM Users WHERE username = ?", (username,))
        conn.commit()
        conn.close()
        return True
    except sqlite3.Error as e:
        print("Error deleting user account:", e)
        return False

def delete_submission(submission_id, user_id): #function for deleting a submission
    try:
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        #delete the submission that belongs to specific user
        c.execute("DELETE FROM Submissions WHERE SubmissionID = ? AND UserID = ?", (submission_id, user_id))
        conn.commit()
        conn.close()
        return True
    except sqlite3.Error as e:
        print("Error deleting submission:", e)
        return False


       
       

def find_suitable_extension(filename):
    pattern = r'\.(' + '|'.join(['jpg', 'jpeg', 'png', 'gif', 'bmp']) + ')$' #regular expression to match the file extension
    match = re.search(pattern, filename) #search for the pattern in the filename
    allowed_format = False
    
    if match:
        extension = match.group(1).lower() #Extract the file extension from the matched group
        print(f"The file extension of '{filename}' is '{extension}'.")
        allowed_format = True
        print(f"'{extension}' is an allowed file image.")
        return allowed_format
    else:
        print(f"The file extension of '{filename}' is '{extension}'.")
        print(f"'{extension}' is not an allowed file image.")
        return False  # Return False if no allowed extension found
    
def find_filename(filename):
    name = ''
    dot_found = False
    reversed_filename = filename[::-1] #reverses filename
    for char in (reversed_filename): #iterates the reverse of filename
        if char == '.': #after dot is found start capturing characters
            dot_found = True
            continue
        
        if dot_found: #and char.isalnum():
            name = char + name # after dot is found, it starts capturing the charecters
        elif dot_found: # If a dot has been found but the character is not alphanumeric (e.g., space), break #######
            break
    return name
  



###################################################################################################################


@app.route('/')
def return_page():
    return render_template('login.html')

@app.route('/login')
def return_login_page():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login_():
    conn = create_connection()
    c = conn.cursor()
    username = request.form['username']
    password = request.form['password']
    #nickname = get_nickname(username, password) #######
    if check_user_exists(username):
        if check_username_password_match(username, password):
            user_id = get_user_id(username)
            user_nickname = get_nickname(username, password)
            session['logged_in'] = True #set session variable for logged-in user
            session['username'] = username #the username is stored in the session
            session['nickname'] = user_nickname
            session['user_id'] = user_id
            #session['nickname'] = nickname ########
            return render_template('main_page.html') #, nickname=nickname)
        else:
            message = "Account does not exist!"
            return render_template('login.html', message=message)
    else:
        message = "Username does not exist!"
        return render_template('login.html', message=message)
        

@app.route('/register') #might not need this?
def return_register_page():
    return render_template('register.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
        conn = create_connection()
        c = conn.cursor()
        if request.method == 'POST':
            username = request.form['username']
            password = request.form['password']  
            email = request.form['email'] 
            nickname = request.form['nickname']
            user = (username, password, email, nickname) #tuple
 
            if insert_user_if_not_exists(email, username, password, nickname):
                #user_id = get_user_id(username)
                session['logged_in'] = True  #set session variable for registered user
                session['username'] = username  #store the username in the session
                session['nickname'] = nickname
                #session['user_id'] = user_id
                return render_template('main_page.html', nickname=nickname)
            else:
                print('Username or email already exists!')
                message = "Username or email already exists!"
                return render_template('register.html', message=message)
        #else:
            #return render_template('register.html')

        #c.execute("INSERT INTO User(Username, Password, Email, Name) VALUES (?, ?, ?, ?)", (username, password, email, nickname))
        #conn.commit()
            
#register
#check if already taken
#tell user to do it again 
#if not insert all data u retrieved from user into database
            
@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    session.pop('username', None)
    #return redirect(url_for('login'))
    return render_template('login.html')


@app.route('/main_page', methods=['GET', 'POST'])
def main_page():
    if 'logged_in' in session:
        if request.method == 'POST':
            # If a dance pose is selected, store it in the session and redirect to the upload photo page
            selected_dance_pose = request.form.get('selected_dance_pose')
            session['selected_dance_pose'] = selected_dance_pose
            return redirect(url_for('upload_photo'))
        else:
            # If it's a GET request, render the main_page.html template
            nickname = session.get('nickname')
            return render_template('main_page.html', nickname=nickname)
    else:
        return redirect(url_for('login'))
    
@app.route('/profile')
def profile():
    if 'logged_in' in session:  
        user_id = session['user_id']
        user_info = get_user_info(user_id)
        submissions = get_previous_submissions(user_id)
        return render_template('profile.html', user_name=user_info[0], user_email=user_info[1], user_username=user_info[2], submissions=submissions)
    else:
        return render_template('register.html')
   


# @app.route('/upload_photo')
# def upload_photo():
#     if 'logged_in' in session:
#         selected_dance_pose = session.get('selected_dance_pose')
#         if selected_dance_pose:
#             return render_template('upload_photo.html', selected_dance_pose=selected_dance_pose)
#         else:
#             return redirect(url_for('main_page'))
#     else:
#         return redirect(url_for('login'))
        
# @app.route('/upload_photo', methods=['POST'])
# def upload():
#     if 'image' in request.files:
#         file = request.files['image']
#         if file.filename != '':
#             print(file.filename, file)
#             if find_suitable_extension(file):
#                 file_path = r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\CodeTest1\temporary_images' + '/' + file.filename
#                 file.save(file_path)
#                 return 'File uploaded successfully'
#             else:
#                 return 'File name not suitable'
#     return 'No file uploaded.'

# @app.route('/upload_photo', methods=['GET', 'POST']) #############mine##############
# def upload_photo():
#     if 'logged_in' in session:
#         if request.method == 'POST':
#             if 'image' in request.files:
#                 file = request.files['image']
#                 if file.filename != '':
#                     print(file.filename, file)
#                     filename = secure_filename(file.filename)
#                     print(filename)
#                     if find_suitable_extension(file):
#                         file_path = r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\CodeTest1\temporary_images' + '/' + file.filename
#                         file.save(file_path)
#                         print('File uploaded successfully')
#                         return render_template('results.html')
#                     else:
#                         print('File name not suitable')
#                         message = "File name not suitable. Please choose a different file"
#                         return render_template('upload_photo', message=message)
#             return 'No file uploaded.'
#         else:
#             selected_dance_pose = session.get('selected_dance_pose')
#             if selected_dance_pose:
#                 return render_template('upload_photo.html', selected_dance_pose=selected_dance_pose)
#             else:
#                 return redirect(url_for('main_page'))
#     else:
#         return redirect(url_for('login'))

@app.route('/upload_photo', methods=['GET','POST'])
def upload_photo():
    app.config['upload_folder'] = r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\temporary_images'
    if 'logged_in' in session:
        if request.method == 'POST':
            if 'image' in request.files:
                file = request.files['image']
                if file.filename != '':
                    filename = secure_filename(file.filename)  #extract filename from fileStorage
                    print(filename, file)
                    if find_suitable_extension(filename):  #pass filename to the function
                        file_path = os.path.join(app.config['upload_folder'], filename)
                        file.save(file_path)
                        print('File uploaded successfully')
                        return render_template('results.html')
                    else:
                        print('File name not suitable')
                        message = "File name not suitable. Please choose a different file"
                        return render_template('register.html', message=message)
            return 'No file uploaded.'
        else:
            selected_dance_pose = session.get('selected_dance_pose')
            if selected_dance_pose:
                return render_template('upload_photo.html', selected_dance_pose=selected_dance_pose)
            else:
                return redirect(url_for('main_page'))
    else:
        return redirect(url_for('login'))
    


@app.route('/results', methods=['POST'])
def results():
    if 'logged_in' in session:
        if 'selected_dance_pose' in session:
            pose_id = session.get('selected_dance_pose')
        
            overall_score = request.form.get('overall_score')
            improvement_score = request.form.get('improvement_score')
            user_id = session.get('user_id')
            insert_scores_and_submissions(user_id, pose_id, overall_score, improvement_score)
        
            return render_template('results.html')
        else:
            return render_template('main_menu')
    else:
        return render_template('login.html')



 #####MODEL#######################################################################################################   
# from keras.models import model_from_json

# #load json and create model
# file = open("model3.json", 'r')
# loaded_model_json = file.read()
# file.close()

# model = model_from_json(loaded_model_json)

# #load weights
# model.load_weights("model3.h5")

# Result = model.predict(r"C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\static_images\arabesque.jpg")





# model = tf.keras.models.load_model(r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\model.h5')
# #model = load_model('/path/to/your/model.h5')

# # Define a function to preprocess input image
# def preprocess_image(image):
#     # Preprocess the image (resize, normalize, etc.)
#     # Example:
#     preprocessed_image = image / 255.0  # Normalize pixel values
#     preprocessed_image = np.expand_dims(preprocessed_image, axis=0)  # Add batch dimension
#     return preprocessed_image
    


# import tensorflow.keras.backend as K

# # Function to fix BatchNormalization layer configuration
# def fix_batch_norm_config(config):
#     if 'axis' in config and isinstance(config['axis'], list):
#         config['axis'] = config['axis'][0]  # Assuming the first element of the list should be used
#     return config

# # Load the model
# model_path = r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\model.h5'
# model = tf.keras.models.load_model(model_path, custom_objects={'BatchNormalization': tf.keras.layers.BatchNormalization})

# # Fix BatchNormalization layer configuration
# model_config = model.get_config()
# for layer in model_config['layers']:
#     class_name = layer['class_name']
#     if class_name == 'BatchNormalization':
#         layer['config'] = fix_batch_norm_config(layer['config'])

# # Reconstruct the model
# model = tf.keras.models.model_from_config(model_config)





# # Custom BatchNormalization layer with modified deserialization
# class CustomBatchNormalization(tf.keras.layers.BatchNormalization):
#     def from_config(cls, config):
#         if 'axis' in config:
#             config['axis'] = int(config['axis'][0])  # Convert the first element of the list to an integer
#         return super().from_config(config)

# # Function to fix BatchNormalization layer configuration
# def fix_batch_norm_config(config):
#     if 'axis' in config:
#         config['axis'] = int(config['axis'][0])  # Convert the first element of the list to an integer
#     return config

# # Load the model
# model_path = r'C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\model.h5'

# # Load the model with custom BatchNormalization layer
# model = tf.keras.models.load_model(model_path, custom_objects={'BatchNormalization': CustomBatchNormalization})

# # Fix BatchNormalization layer configuration
# model_config = model.get_config()
# for layer in model_config['layers']:
#     class_name = layer['class_name']
#     if class_name == 'BatchNormalization':
#         layer['config'] = fix_batch_norm_config(layer['config'])

# # Reconstruct the model
# model = tf.keras.models.model_from_config(model_config)


# # Custom BatchNormalization class for deserialization
# class CustomBatchNormalization(tf.keras.layers.BatchNormalization):
#     def __init__(self, *args, **kwargs):
#         super(CustomBatchNormalization, self).__init__(*args, **kwargs)

# def load_model():
#     # Load model with custom objects
#     return tf.keras.models.load_model('model.h5', custom_objects={'CustomBatchNormalization': CustomBatchNormalization})

# model = load_model()

# @app.route('/result', methods=['POST'])
# def predict():
#     if request.method == 'POST':
#         file = request.files['file']
#         if file:
#             image = cv2.imdecode(np.fromstring(file.read(), np.uint8), cv2.IMREAD_UNCHANGED)
#             image_resized = cv2.resize(image, (180, 180))
#             image = np.expand_dims(image_resized, axis=0)
#             pred = model.predict(image)
#             class_names = ['arabesque', 'jazz_fourth', 'retire']  # Define your class names here
#             predicted_class_index = np.argmax(pred)
#             output_class = class_names[predicted_class_index]
#             return render_template('result.html', prediction=output_class)
#     return render_template('index.html')



###################################################################################################################
# @app.route('/results', methods=['POST'])
# def predict():
#     # Get the uploaded image file
#     file = request.files['file']

#     # Read the image file and preprocess it
#     image = tf.image.decode_image(file.read(), channels=3)
#     image = preprocess_image(image)

#     # Make prediction with the model
#     prediction = model.predict(image)

#     # Process prediction result (e.g., get class label)
#     predicted_class = np.argmax(prediction)

#     # Display the predicted class on the webpage
#     return f'The predicted class is {predicted_class}'











    
# @app.route('/upload_photo', methods=['GET', 'POST'])
# def upload_photo():
#     if 'selected_dance_pose' not in session:
#         return redirect(url_for('mainpage'))  # Redirect to mainpage if no dance pose is selected
#     if request.method == 'POST':
#         # Assume the form contains information about the uploaded photo
#         # Save the photo and its information
#         uploaded_photo = request.files['photo']
#         # Process the uploaded photo
#         # ...
#         # Retrieve the selected dance pose image from the session
#         selected_dance_pose = session['selected_dance_pose']

#         # Do something with the selected dance pose image and the uploaded photo
#         # For example, you can save the uploaded photo with the selected dance pose image name
#         return redirect(url_for('mainpage'))  # Redirect back to the mainpage after uploading
#     return render_template('upload.html')

# @app.route('/select_dance_pose', methods=['POST'])
# def select_dance_pose():
#     if request.method == 'POST':
#         selected_dance_pose = request.form['selected_dance_pose']
#         session['selected_dance_pose'] = selected_dance_pose
#         return redirect(url_for('upload_photo'))    
   
# @app.route('/upload_image', methods=['GET', 'POST'])
# def upload_image():
#     if 'logged_in' in session:
#         selected_pose = session.get('selected_pose')
#         if selected_pose:
#             if request.method == 'POST':
#                 file = request.files['file']
#                 if file.filename == '':
#                     return redirect(request.url)
#                 if file and allowed_file(file.filename):
#                     # Perform file handling logic
#                     # For demonstration purposes, just redirect back to main page
#                     return redirect(url_for('main_page'))
#                 else:
#                     message = "Please upload a .jpg file."
#                     return render_template('upload_image.html', selected_photo=selected_photo, message=message)
#             else:
#                 return render_template('upload_image.html', selected_photo=selected_photo)
#         else:
#             # Handle case where no photo was selected
#             return redirect(url_for('main_page'))
#     else:
#         return redirect(url_for('login'))


# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() == 'jpg' 

if __name__=='__main__':
    app.run()
    app.run(debug=True)