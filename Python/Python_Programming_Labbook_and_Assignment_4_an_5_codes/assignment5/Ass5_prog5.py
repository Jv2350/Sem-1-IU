# Write a Python program to calculate the SHA-256 hash of a file and to verify whether a file has been modified by 
# comparing it with a stored hash value.

import hashlib
import os

def get_file_hash(filename):
    sha = hashlib.sha256()
    with open(filename, "rb") as f:
        # Read in chunks so large files work too
        while True:
            chunk = f.read(4096)
            if not chunk:
                break
            sha.update(chunk)
    return sha.hexdigest()

filename = input("Enter file name: ")

if not os.path.exists(filename):
    print("File not found")
    exit()

hash_file = filename + ".hash"

if not os.path.exists(hash_file):
    # First run: calculate and store the hash
    h = get_file_hash(filename)
    with open(hash_file, "w") as f:
        f.write(h)
    print("SHA-256:", h)
    print("Hash stored in", hash_file)
else:
    # Later runs: compare with the stored hash
    with open(hash_file, "r") as f:
        stored_hash = f.read().strip()
    current_hash = get_file_hash(filename)
    print("Stored hash :", stored_hash)
    print("Current hash:", current_hash)
    if stored_hash == current_hash:
        print("File is NOT modified")
    else:
        print("File HAS been modified")
