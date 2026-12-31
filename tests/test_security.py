
from security import EncryptionManager


def test_encryption_and_decryption(tmp_path):

    # Use a temporary encryption key
    key_file = tmp_path / "test_encryption.key"

    security = EncryptionManager(
        key_file=str(key_file)
    )

    original = "Jane Smith | jane@gmail.com"

    # Encrypt sensitive information
    encrypted = security.encrypt(original)

    # Decrypt the information
    decrypted = security.decrypt(encrypted)

    # Verify encryption and decryption
    assert original == decrypted
    assert encrypted != original.encode("utf-8")
    assert original.encode("utf-8") not in encrypted
