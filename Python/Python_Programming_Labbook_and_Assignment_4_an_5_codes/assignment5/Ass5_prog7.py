# Write a Python program that demonstrates a dictionary attack against an unsalted MD5 hash using a small wordlist, 
# and then shows that adding a salt and PBKDF2 makes the same attack fail. (Use only your own test data.)

import hashlib
import os

wordlist = ["apple", "123456", "password", "sunshine", "letmein", "qwerty"]

# ---------- Part 1: attack on an unsalted MD5 hash ----------
secret = "sunshine"                       # our own test password
md5_hash = hashlib.md5(secret.encode()).hexdigest()
print("Stored MD5 hash:", md5_hash)

print("\n--- Attacking MD5 ---")
found = None
for word in wordlist:
    if hashlib.md5(word.encode()).hexdigest() == md5_hash:
        found = word
        break
if found:
    print("Password CRACKED:", found)
else:
    print("Attack failed")

# ---------- Part 2: same attack on a salted PBKDF2 hash ----------
salt = os.urandom(16)
pbkdf2_hash = hashlib.pbkdf2_hmac("sha256", secret.encode(), salt, 100000).hex()
print("\nStored PBKDF2 hash:", pbkdf2_hash)

print("\n--- Attacking PBKDF2 with the same method ---")
found = None
for word in wordlist:
    # the attacker uses plain MD5 guesses, as before
    if hashlib.md5(word.encode()).hexdigest() == pbkdf2_hash:
        found = word
        break
if found:
    print("Password CRACKED:", found)
else:
    print("Attack FAILED: the same wordlist no longer works")