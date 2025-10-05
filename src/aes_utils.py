from Crypto.Cipher import AES
from exceptions import InvalidKeyError
import base64


class AESEncryption:
    def __init__(self, key):
        self.key = self._validate_key(key)
    
    def _validate_key(self, key):
        if len(key) not in [16, 24, 32]:
            # Raise custom InvalidKeyError with provided key for clarity
            raise InvalidKeyError(key)
        return key.encode('utf-8')

    def encrypt(self, plaintext):
        cipher = AES.new(self.key, AES.MODE_GCM)
        ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode('utf-8'))
        nonce = cipher.nonce
        # Encode as base64 string: nonce|tag|ciphertext
        blob = nonce + tag + ciphertext
        return base64.b64encode(blob).decode('utf-8')

    def decrypt(self, encoded_blob):
        # Accept base64-encoded string produced by encrypt()
        blob = base64.b64decode(encoded_blob)
        # GCM nonce is 16 bytes in PyCryptodome by default; tag is 16 bytes
        nonce = blob[:16]
        tag = blob[16:32]
        ciphertext = blob[32:]
        cipher = AES.new(self.key, AES.MODE_GCM, nonce=nonce)
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)
        return plaintext.decode('utf-8')

    def encrypt_file(self, input_file, output_file):
        try:
            with open(input_file, 'r') as f:
                plaintext = f.read()
            encoded_blob = self.encrypt(plaintext)
            with open(output_file, 'w') as f:
                f.write(encoded_blob)
        except FileNotFoundError:
            raise FileNotFoundError(f"The file {input_file} was not found.")
        except Exception as e:
            raise Exception(f"An error occurred during encryption: {str(e)}")

    def decrypt_file(self, input_file, output_file):
        try:
            with open(input_file, 'r') as f:
                encoded_blob = f.read()
            plaintext = self.decrypt(encoded_blob)
            with open(output_file, 'w') as f:
                f.write(plaintext)
        except FileNotFoundError:
            raise FileNotFoundError(f"The file {input_file} was not found.")
        except Exception as e:
            raise Exception(f"An error occurred during decryption: {str(e)}")