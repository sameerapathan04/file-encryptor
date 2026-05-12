import getpass
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Random import get_random_bytes

def get_key(password, salt):
    return PBKDF2(password, salt, dkLen=32)

def encrypt_file(filename, password):
    salt = get_random_bytes(16)
    key = get_key(password, salt)

    cipher = AES.new(key, AES.MODE_EAX)

    with open(filename, 'rb') as f:
        data = f.read()

    ciphertext, tag = cipher.encrypt_and_digest(data)

    with open(filename + ".enc", 'wb') as f:
        f.write(salt)
        f.write(cipher.nonce)
        f.write(tag)
        f.write(ciphertext)

    print("File Encrypted!")

def decrypt_file(filename, password):
    with open(filename, 'rb') as f:
        salt = f.read(16)
        nonce = f.read(16)
        tag = f.read(16)
        ciphertext = f.read()

    key = get_key(password, salt)

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)

    try:
        data = cipher.decrypt_and_verify(ciphertext, tag)

        with open("output.txt", 'wb') as f:
            f.write(data)

        print("File Decrypted!")

    except:
        print("Wrong password or file corrupted!")

print("1. Encrypt")
print("2. Decrypt")

choice = input("Enter choice: ")
file = input("Enter file name: ")
password = getpass.getpass("Enter password: ")

if choice == '1':
    encrypt_file(file, password)
elif choice == '2':
    decrypt_file(file, password)
else:
    print("Invalid choice")