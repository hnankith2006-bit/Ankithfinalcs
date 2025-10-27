from cryptography.fernet import Fernet
import hashlib

def generate_key():
    key = Fernet.generate_key()
    with open("key.key", "wb") as key_file:
        key_file.write(key)
    print("Key generated and saved as key.key")

def load_key():
    return open("key.key", "rb").read()

def encrypt_file(filename):
    key = load_key()
    f = Fernet(key)
    with open(filename, "rb") as file:
        data = file.read()
    encrypted = f.encrypt(data)
    with open(filename + ".enc", "wb") as file:
        file.write(encrypted)
    print(f"{filename} encrypted successfully!")

def decrypt_file(filename):
    key = load_key()
    f = Fernet(key)
    with open(filename, "rb") as file:
        data = file.read()
    decrypted = f.decrypt(data)
    with open(filename.replace(".enc", "_decrypted"), "wb") as file:
        file.write(decrypted)
    print(f"{filename} decrypted successfully!")

if __name__ == "__main__":
    print("1. Generate Key\n2. Encrypt File\n3. Decrypt File")
    choice = input("Choose option: ")

    if choice == "1":
        generate_key()
    elif choice == "2":
        fname = input("Enter file name: ")
        encrypt_file(fname)
    elif choice == "3":
        fname = input("Enter .enc file name: ")
        decrypt_file(fname)
    else:
        print("Invalid choice")
