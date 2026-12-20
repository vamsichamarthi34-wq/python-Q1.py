
# Q1: Username Validation System

# Accept username from user
username = input("Enter your username: ")

# Check username conditions
if len(username.strip()) == 0:
    print("Invalid Username: Username cannot contain only spaces.")

elif len(username) < 5:
    print("Invalid Username: Username must contain at least 5 characters.")

elif username.lower() == "admin":
    print("Invalid Username: Admin username is not allowed.")

else:
    print("Valid Username!")
 