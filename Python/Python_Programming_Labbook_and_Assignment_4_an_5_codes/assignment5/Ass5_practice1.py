# Pracice Set
# Write a menu-driven user registration and login program: passwords are stored as salted hashes in a file 
# (never as plain text); allow only 3 login attempts; enforce a password-strength policy at registration.

import hashlib
import os
import re

USER_FILE = "users.txt"

def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000)

def check_strength(password):
    if len(password) < 8:
        return "Password must be at least 8 characters"
    if not re.search("[A-Z]", password):
        return "Password needs an uppercase letter"
    if not re.search("[a-z]", password):
        return "Password needs a lowercase letter"
    if not re.search("[0-9]", password):
        return "Password needs a digit"
    if not re.search("[^A-Za-z0-9]", password):
        return "Password needs a special character"
    return None   # None means the password is OK

def load_users():
    users = {}
    if os.path.exists(USER_FILE):
        with open(USER_FILE) as f:
            for line in f:
                name, salt, h = line.strip().split(":")
                users[name] = (salt, h)
    return users

def register():
    users = load_users()
    username = input("Choose a username: ").strip()
    if username == "" or ":" in username:
        print("Invalid username")
        return
    if username in users:
        print("Username already exists")
        return
    password = input("Choose a password: ")
    problem = check_strength(password)
    if problem:
        print(problem)
        return
    salt = os.urandom(16)
    h = hash_password(password, salt)
    with open(USER_FILE, "a") as f:
        f.write(f"{username}:{salt.hex()}:{h.hex()}\n")
    print("Registration successful")

def login():
    users = load_users()
    username = input("Username: ").strip()
    if username not in users:
        print("User not found")
        return
    salt = bytes.fromhex(users[username][0])
    stored = users[username][1]
    for attempt in range(1, 4):
        password = input(f"Password (attempt {attempt}/3): ")
        if hash_password(password, salt).hex() == stored:
            print("Login successful. Welcome,", username)
            return
        print("Wrong password")
    print("Too many failed attempts. Login blocked.")

while True:
    print("\n1. Register\n2. Login\n3. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        break
    else:
        print("Invalid choice")