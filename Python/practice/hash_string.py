import hashlib

text = input("Enter the string: ")

data = text.encode()

print(f"Md5 of {text} is {hashlib.md5(data).hexdigest()}")
print(f"SHA-1 of {text} is {hashlib.sha1(data).hexdigest()}")
print(f"SHA-256 of {text} is {hashlib.sha256(data).hexdigest()}")


