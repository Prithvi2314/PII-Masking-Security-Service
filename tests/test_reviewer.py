
import pytest
from reviewer import Reviewer
from masker import PIIMasker


def test_reviewer_authorization():

    masker = PIIMasker()
    reviewer = Reviewer()

    document_id = "reviewer-pytest-001"

    original_text = """
    Client: Jane Smith
    Email: jane@gmail.com
    Phone: 9876543210
    """

    # Mask original text
    masked_text = masker.mask_text(
        document_id, original_text
    )

    # Verify unauthorized access is blocked
    with pytest.raises(PermissionError):
        reviewer.unmask_for_reviewer(
            document_id,
            masked_text,
            authorized=False
        )

    # Verify authorized restoration
    restored_text = reviewer.unmask_for_reviewer(
        document_id,
        masked_text,
        authorized=True
    )

    assert "Jane Smith" in restored_text
    assert "jane@gmail.com" in restored_text
    assert "9876543210" in restored_text
