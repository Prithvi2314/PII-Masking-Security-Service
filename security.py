
from cryptography.fernet import Fernet
from pathlib import Path


class EncryptionManager:

    def __init__(self, key_file="data/encryption.key"):

        self.key_file = Path(key_file)
        self.key_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        if self.key_file.exists():
            self.key = self.key_file.read_bytes()
        else:
            self.key = Fernet.generate_key()
            self.key_file.write_bytes(self.key)

        self.cipher = Fernet(self.key)

    def encrypt(self, data):

        encrypted_data = self.cipher.encrypt(
            data.encode("utf-8")
        )

        return encrypted_data

    def decrypt(self, encrypted_data):

        decrypted_data = self.cipher.decrypt(
            encrypted_data
        )

        return decrypted_data.decode("utf-8")
