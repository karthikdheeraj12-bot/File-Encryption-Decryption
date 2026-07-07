# ==========================================
# Project : File Encryption & Decryption
# Author  : Golla Ramesh Karthik Dheeraj
# Internship : Codveda Technologies
# ==========================================

from cryptography.fernet import Fernet
import os

KEY_FILE = "key.key"


def generate_key():
    key = Fernet.generate_key()

    with open(KEY_FILE, "wb") as file:
        file.write(key)

def load_key():
    with open(KEY_FILE, "rb") as file:
        return file.read()
    
if not os.path.exists(KEY_FILE):
    generate_key()

def encrypt_file():

    filename = input("Enter file name to encrypt: ")

    if not os.path.exists(filename):
        print("\nFile not found!")
        return

    key = load_key()
    cipher = Fernet(key)

    with open(filename, "rb") as file:
        data = file.read()

    encrypted_data = cipher.encrypt(data)

    encrypted_filename = "encrypted_" + filename

    with open(encrypted_filename, "wb") as file:
        file.write(encrypted_data)

    print(f"\nFile encrypted successfully!")
    print(f"Saved as: {encrypted_filename}")

def decrypt_file():

    filename = input("Enter encrypted file name: ")

    if not os.path.exists(filename):
        print("\nFile not found!")
        return

    key = load_key()
    cipher = Fernet(key)

    with open(filename, "rb") as file:
        encrypted_data = file.read()

    try:
        decrypted_data = cipher.decrypt(encrypted_data)
    except:
        print("\nInvalid encrypted file or wrong key!")
        return

    decrypted_filename = "decrypted_" + filename.replace("encrypted_", "")

    with open(decrypted_filename, "wb") as file:
        file.write(decrypted_data)

    print("\nFile decrypted successfully!")
    print(f"Saved as: {decrypted_filename}")

def menu():

    print("\n" + "=" * 45)
    print(" FILE ENCRYPTION & DECRYPTION ")
    print("=" * 45)
    print("1. Encrypt File")
    print("2. Decrypt File")
    print("3. Exit")
    print("=" * 45)

while True:

    menu()

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        encrypt_file()

    elif choice == "2":
         decrypt_file()

    elif choice == "3":
        print("\nThank you for using the program!")
        break

    else:
        print("\nInvalid choice!")