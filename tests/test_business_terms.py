
from masker import PIIMasker
from storage import MappingStorage


def test_business_terms_are_preserved(tmp_path):

    masker = PIIMasker()

    # Use a temporary database
    database_path = tmp_path / "business_terms.db"
    masker.storage = MappingStorage(
        database_path=str(database_path)
    )

    original_text = """
    The S&P 500 is a major stock market index.
    Microsoft reported strong financial performance.
    The investment portfolio tracks market trends.
    """

    masked_text = masker.mask_text(
        "business-test-001",
        original_text
    )

    # Ordinary business terms should remain unchanged
    assert "S&P 500" in masked_text
    assert "Microsoft" in masked_text
    assert "investment portfolio" in masked_text

    # No unnecessary masking should occur
    assert masked_text == original_text
