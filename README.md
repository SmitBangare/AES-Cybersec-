# Text File Encryption and Decryption using AES

## Overview
This project implements symmetric encryption and decryption of text files using the Advanced Encryption Standard (AES) algorithm.
It uses AES-GCM (authenticated encryption) and encodes the encrypted output as base64 text for simple file handling.

## Features
- Encrypts text from an input file (`input.txt`) and saves the encrypted content to `encrypted.txt`.
- Decrypts the content from `encrypted.txt` and saves the decrypted text to `decrypted.txt`.
- Handles errors related to file operations and invalid encryption keys.

## Requirements
- Python 3.x
- `pycryptodome` library

## Setup
1. Clone the repository:
   ```
   git clone <repository-url>
   cd Text-File-Encryption-and-Decryption-using-AES
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Place the text you want to encrypt in a file named `input.txt` in the project directory.
2. Run the application (provide a 16/24/32-character key via env or CLI):
   ```
   # using env var
   set AES_KEY=0123456789abcdef
   python src/main.py

   # or pass as first argument
   python src/main.py 0123456789abcdef
   ```

3. The encrypted content (base64) will be saved in `encrypted.txt`, and the decrypted content will be saved in `decrypted.txt`.

## Error Handling
The application includes error handling for:
- Missing input files
- Invalid encryption keys
- Other file-related issues

## Contributing
Feel free to submit issues or pull requests for improvements or bug fixes.

## License
This project is licensed under the MIT License.