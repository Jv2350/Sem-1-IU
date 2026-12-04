import hashlib
import os

password = "Enter a password to store: "

salt = os.urandom(16)

hash_value = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100000)


with open("hash_password.txt",'w') as f:
    f.write(salt.hex()+'\n')
    f.write(hash_value.hex()+'\n')

print(salt.hex())
print(hash_value.hex())
