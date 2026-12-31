
from masker import PIIMasker
from storage import MappingStorage


def test_masking_storage_and_restoration(tmp_path):

    # Create a temporary encrypted database
    database_path = tmp_path / "test_mappings.db"

    masker = PIIMasker()
    masker.storage = MappingStorage(
        database_path=str(database_path)
    )

    document_id = "pytest-integration-001"

    original_text = """
    Client: Jane Smith
    Email: jane@gmail.com
    Phone: 9876543210
    SSN: 987-65-4321
    Account: AC-99120
    Investment amount: $25,000
    """

    # Mask PII
    masked_text = masker.mask_text(
        document_id, original_text
    )

    # Verify masking
    assert "[PERSON_1]" in masked_text
    assert "[EMAIL_1]" in masked_text
    assert "[PHONE_1]" in masked_text
    assert "[SSN_1]" in masked_text
    assert "[ACCOUNT_1]" in masked_text
    assert "[DOLLAR_1]" in masked_text

    assert "Jane Smith" not in masked_text
    assert "jane@gmail.com" not in masked_text

    # Restore original text
    restored_text = masker.unmask_text(
        document_id, masked_text
    )

    assert "Jane Smith" in restored_text
    assert "jane@gmail.com" in restored_text
    assert "9876543210" in restored_text
    assert "987-65-4321" in restored_text
    assert "AC-99120" in restored_text
    assert "$25,000" in restored_text
