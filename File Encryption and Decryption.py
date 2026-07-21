# File Encryption and Decryption

from cryptography.fernet import Fernet
from cryptography.fernet import InvalidToken
import os

KEY_FILE = "secret.key"

# Function to generate and save a key

def generate_key():
    key = Fernet.generate_key()     # Generate a random 44 character long output
    with open(KEY_FILE, "wb") as key_file:   # Here 'wb' represents write-binary
        key_file.write(key)

# Function to load the key

def load_key():
    return open(KEY_FILE, "rb").read()      # Here 'rb' represents read-binary

# Function to encrypt a file

def encrypt(filename, key):
    f = Fernet(key)
    with open(filename, "rb") as file:
        file_data = file.read()
    encrypted_data = f.encrypt(file_data)
    with open(filename, "wb") as file:
        file.write(encrypted_data)

# Function to decrypt a file

def decrypt(filename, key):
    f = Fernet(key)
    with open(filename, "rb") as file:
        encrypted_data = file.read()
    try:
        decrypted_data = f.decrypt(encrypted_data)
        with open(filename, "wb") as file:
            file.write(decrypted_data)
    except InvalidToken:
        print("Invalid key or corrupted/already-decrypted file")
        return

# Main execution logic

# Only generate a new key if one doesn't already exist,
# otherwise every run would overwrite it and break old encrypted files
if not os.path.exists(KEY_FILE):
    generate_key()

key = load_key()

choice = input("Enter E to encrypt or D to decrypt the file: ").lower()  # lower helps to get ans in lower case

if choice == 'e':
    filename = input("Enter the file name to encrypt (including extension): ")
    if os.path.exists(filename):
        encrypt(filename, key)
        print("File encrypted successfully")
    else:
        print("File not found")

elif choice == 'd':
    filename = input("Enter the file name to decrypt (including extension): ")
    if os.path.exists(filename):
        decrypt(filename, key)
        print("File decrypted successfully")
    else:
        print("File not found")

else:
    print("Invalid choice")
