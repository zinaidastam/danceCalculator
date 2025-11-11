from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
from sqlite3 import Error
from werkzeug.utils import secure_filename
import re
import os
import tensorflow as tf
#from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
import cv2

dance_db = r"C:\Users\znsta\OneDrive - St. John the Baptist School\Computing\NEA\DANCE_CALCULATOR_APP\Database\dance.db"

def find_filename(filename):
    name = ''
    dot_found = False
    reversed_filename = filename[::-1] #reverses filename
    for char in (reversed_filename): #iterates the reverse of filename
        if char == '.': #after dot is found start capturing characters
            dot_found = True
            continue
        
        if dot_found: #and char.isalnum(): ####
            name = char + name # after dot is found, it starts capturing the charecters
        elif dot_found: # If a dot has been found but the character is not alphanumeric (e.g., space), break #######
            break
    return name

print(find_filename('ballet1.jpg'))

# def is_image_file(filename):
#     # Get the file extension using the custom parser
#     extension = find_extension(filename)
    
#     # Check if the file extension is one of the allowed image formats
#     allowed_formats = ['jpg', 'jpeg', 'png', 'gif', 'bmp']
#     return extension in allowed_formats or filename.lower().endswith(tuple('.' + format for format in allowed_formats))

# # Example usage:
# filename = 'example.jpg'
# if is_image_file(filename):
#     print(f"{filename} is an allowed image file.")
# else:
#     print(f"{filename} is not an allowed image file.")


def get_nickname(username):
       try:
        conn = sqlite3.connect(dance_db)
        c = conn.cursor()
        c.execute("SELECT Name FROM Users WHERE username = ? ", (username))
        user_nickname = c.fetchone()  #fetches the first matching user
        conn.close()
        if user_nickname:
            return user_nickname[3]  #return the 3rd column (nickname)
        else:
            return None
       except sqlite3.Error as e:
           return e  



print(get_nickname('dancer1'))


# def find_extension(filename):
#     dot_index = -1
    
#     # Find the last dot in the filename
#     for i in range(len(filename) - 1, -1, -1):
#         if filename[i] == '.':
#             dot_index = i
#             break
    
#     # If a dot is found, extract the extension
#     if dot_index != -1:
#         extension = filename[dot_index + 1:]
#         return extension.lower()
#     else:
#         return ''

# # Example usage:
# filename = 'ballet1.jpg'
# extension = find_extension(filename)
# if extension:
#     print(f"The file extension of '{filename}' is '{extension}'.")
# else:
#     print(f"No file extension found in '{filename}'.")







# def match(pattern, text):
#     if not pattern:
#         return True if not text else False

#     if pattern == '$':
#         return not text

#     if len(pattern) > 1 and pattern[1] == '*':
#         return match_star(pattern[0], pattern[2:], text)

#     if text and (pattern[0] == '.' or pattern[0] == text[0]):
#         return match(pattern[1:], text[1:])
    
#     return False

# def match_star(char, pattern, text):
#     if not text or (char != '.' and char != text[0]):
#         return match(pattern, text)

#     return match(pattern, text) or match_star(char, pattern, text[1:])

# def find_extension(filename):
#     pattern = r'\.([^.]+)$'
#     return extract_extension(pattern, filename)

# def extract_extension(pattern, text):
#     if not pattern:
#         return text

#     if match(pattern, text):
#         return text[len(text) - len(match.group(1)) - 1:]

#     return ''

# # Example usage:
# filename = 'ballet1.jpg'
# extension = find_extension(filename)
# if extension:
#     print(f"The file extension of '{filename}' is '{extension}'.")
# else:
#     print(f"No file extension found in '{filename}'.")









# import re

# def find_extension(filename):
#     pattern = r'\.(' + '|'.join(['jpg', 'jpeg', 'png', 'gif', 'bmp']) + ')$' #regular expression to match the file extension
#     match = re.search(pattern, filename) #search for the pattern in the filename
#     allowed_format = False
    
#     if match:
#         extension = match.group(1).lower() #Extract the file extension from the matched group
#         print(f"The file extension of '{filename}' is '{extension}'.")
#         allowed_format = True
#         print(f"'{extension}' is an allowed file image.")
#         return allowed_format
#     else:
#         print(f"The file extension of '{filename}' is '{extension}'.")
#         print(f"'{extension}' is not an allowed file image.")
#         return False  # Return False if no allowed extension found



# # Example usage:
# filename = 'ballet1.jpg'
# extension = find_extension(filename)
# print(extension)

# if extension:
#     print(f"The file extension of '{filename}' is '{extension}'.")
# else:
#     print(f"No file extension found in '{filename}'.")
