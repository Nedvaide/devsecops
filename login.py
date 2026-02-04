
import bcrypt
from db import connect

def hash_password(password: str) -> str:
    """Hash a password for storing."""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('ISO-8859-1'), salt)
    return hashed.decode('ISO-8859-1')


def login(username, hash_password):
    if username == "" and hash_password == "":
        return True
    else:
        return False

username = input("Enter your username: ")
hash_password  = input("Enter your password: ")

if login(username, hash_password):
    print("Login successful!")
else:
    print("Invalid username or password.")
