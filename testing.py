import re

# def find_suitable_extension(filename):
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
    
def find_suitable_extension(filename):
    pattern = r'\.(' + '|'.join(['jpg', 'jpeg', 'png', 'gif', 'bmp']) + ')$' #regular expression to match the file extension
    match = re.search(pattern, filename) #search for the pattern in the filename
    
    if match:
        extension = match.group(1).lower() #Extract the file extension from the matched group
        print(f"The file extension of '{filename}' is '{extension}'.")
        print(f"'{extension}' is an allowed file image.")
        return True
    else:
        extension = "No extension"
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
        
        if dot_found: #and char.isalnum(): ####
            name = char + name # after dot is found, it starts capturing the charecters
        elif dot_found: # If a dot has been found but the character is not alphanumeric (e.g., space), break #######
            break
    return name

print(find_suitable_extension('ballet.jpg'))
print(find_suitable_extension('ballet.jpeg'))
print(find_suitable_extension('ballet.png'))
print(find_suitable_extension('ballet.bmp'))
print(find_suitable_extension('ballet.gif'))

print(find_suitable_extension('ballet.webp'))