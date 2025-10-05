# File: /Text-File-Encryption-and-Decryption-using-AES/Text-File-Encryption-and-Decryption-using-AES/src/main.py

from aes_utils import AESEncryption
import os
import sys

def main():
    # Define the input and output file paths
    input_file = 'input.txt'
    encrypted_file = 'encrypted.txt'
    decrypted_file = 'decrypted.txt'
    
    # Check if the input file exists
    if not os.path.exists(input_file):
        print(f"Error: The file '{input_file}' does not exist.")
        return

    # Resolve key from CLI arg or environment variable
    key = None
    if len(sys.argv) > 1:
        key = sys.argv[1]
    else:
        key = os.getenv('AES_KEY')

    if not key:
        print("Error: AES key not provided. Pass as first CLI arg or set AES_KEY env.")
        return

    # Initialize the AESEncryption class
    aes = AESEncryption(key)

    try:
        # Read the content from the input file
        with open(input_file, 'r') as file:
            plaintext = file.read()

        # Encrypt the plaintext (AES-GCM base64 string)
        encrypted_text = aes.encrypt(plaintext)
        with open(encrypted_file, 'w') as file:
            file.write(encrypted_text)
        print(f"Encrypted text written to '{encrypted_file}'.")

        # Decrypt the encrypted text from file
        with open(encrypted_file, 'r') as file:
            encrypted_from_file = file.read()
        decrypted_text = aes.decrypt(encrypted_from_file)
        with open(decrypted_file, 'w') as file:
            file.write(decrypted_text)
        print(f"Decrypted text written to '{decrypted_file}'.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()