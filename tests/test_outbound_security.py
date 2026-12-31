
import json
from masker import PIIMasker
from storage import MappingStorage


def test_outbound_request_contains_no_raw_pii(tmp_path):

    masker = PIIMasker()

    # Use a temporary database
    database_path = tmp_path / "outbound_test.db"
    masker.storage = MappingStorage(
        database_path=str(database_path)
    )

    document_id = "pytest-outbound-security-001"

    original_text = """
    Client: Jane Smith
    Email: jane@gmail.com
    Phone: 9876543210
    SSN: 987-65-4321
    Account: AC-99120
    Investment amount: $25,000
    """

    # Mask sensitive information
    masked_text = masker.mask_text(document_id, original_text)

    # Simulate an outbound LLM request
    outbound_request = {
        "model": "test-model",
        "messages": [
            {"role": "user", "content": masked_text}
        ]
    }

    # Serialize request into bytes
    serialized_request = json.dumps(outbound_request).encode("utf-8")

    sensitive_values = [
        "Jane Smith",
        "jane@gmail.com",
        "9876543210",
        "987-65-4321",
        "AC-99120",
        "$25,000"
    ]

    # Verify raw PII is absent from serialized request
    for value in sensitive_values:
        assert value.encode("utf-8") not in serialized_request, (
            f"PII LEAK DETECTED: {value}"
        )

    # Confirm masked tokens are present
    assert b"[PERSON_1]" in serialized_request
    assert b"[EMAIL_1]" in serialized_request
