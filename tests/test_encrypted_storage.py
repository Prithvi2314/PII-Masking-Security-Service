
import sqlite3
from storage import MappingStorage


def test_encrypted_mapping_not_readable(tmp_path):

    database_path = tmp_path / "secure_test.db"

    storage = MappingStorage(
        database_path=str(database_path)
    )

    document_id = "pytest-encryption-check-001"

    sample_mapping = {
        "[PERSON_1]": "Jane Smith",
        "[EMAIL_1]": "jane@gmail.com",
        "[ACCOUNT_1]": "AC-99120"
    }

    # Save encrypted mapping
    storage.save_mapping(document_id, sample_mapping)

    # Read raw database value without decrypting
    connection = sqlite3.connect(database_path)

    row = connection.execute(
        "SELECT mappings FROM pii_mappings WHERE document_id = ?",
        (document_id,)
    ).fetchone()

    connection.close()

    assert row is not None

    encrypted_mapping = row[0]

    if isinstance(encrypted_mapping, bytes):
        encrypted_mapping = encrypted_mapping.decode("utf-8")

    # Verify original PII is not readable
    assert "Jane Smith" not in encrypted_mapping
    assert "jane@gmail.com" not in encrypted_mapping
    assert "AC-99120" not in encrypted_mapping

    # Verify encrypted data can still be retrieved
    assert storage.get_mapping(document_id) == sample_mapping
