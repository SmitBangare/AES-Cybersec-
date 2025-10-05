class FileNotFoundError(Exception):
    """Exception raised for errors in the file not found."""
    def __init__(self, filename):
        self.filename = filename
        self.message = f"The file '{self.filename}' was not found."
        super().__init__(self.message)


class InvalidKeyError(Exception):
    """Exception raised for errors in the encryption key."""
    def __init__(self, key):
        self.key = key
        self.message = f"The provided encryption key '{self.key}' is invalid."
        super().__init__(self.message)