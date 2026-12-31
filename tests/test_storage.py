
from storage import MappingStorage


def test_save_and_retrieve_mapping(tmp_path):

    # Use a temporary database for testing
    database_path = tmp_path / "test_mappings.db"

    storage = MappingStorage(
        database_path=str(database_path)
    )

    sample_mapping = {
        "[PERSON_1]": "Jane Smith",
        "[EMAIL_1]": "jane@gmail.com",
        "[ACCOUNT_1]": "AC-99120"
    }

    document_id = "pytest-storage-test-001"

    # Save mapping
    storage.save_mapping(document_id, sample_mapping)

    # Retrieve mapping
    retrieved = storage.get_mapping(document_id)

    # Verify saved mapping
    assert retrieved == sample_mapping
