# Q1: Username Validation System

username = input("Enter a username: ")
if username.strip() == "":   
    print("Invalid: username must not contain only spaces.")
elif len(username) < 5:
    print("Invalid: username must contain at least 5 characters.")
elif username.lower() == "admin":   
    print("Invalid: username must not be 'admin'.")
else:
    print("Valid username.")
