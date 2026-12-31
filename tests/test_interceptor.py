
import json
from interceptor import LLMInterceptor
from storage import MappingStorage


def test_llm_and_embedding_interceptors_mask_pii(tmp_path):

    interceptor = LLMInterceptor()

    # Use a temporary database
    database_path = tmp_path / "interceptor_test.db"
    interceptor.masker.storage = MappingStorage(
        database_path=str(database_path)
    )

    original_text = """
    Client: Jane Smith
    Email: jane@gmail.com
    Phone: 9876543210
    Account: AC-99120
    Investment amount: $25,000
    """

    # Test LLM completion wrapper
    llm_request = interceptor.prepare_completion_request(
        "pytest-interceptor-llm-001", original_text
    )

    # Test embedding wrapper
    embedding_request = interceptor.prepare_embedding_request(
        "pytest-interceptor-embedding-001", original_text
    )

    # Serialize both requests
    outbound_data = json.dumps({
        "llm_request": llm_request,
        "embedding_request": embedding_request
    }).encode("utf-8")

    # Check for raw PII
    sensitive_values = [
        "Jane Smith",
        "jane@gmail.com",
        "9876543210",
        "AC-99120",
        "$25,000"
    ]

    for value in sensitive_values:
        assert value.encode("utf-8") not in outbound_data, (
            f"PII LEAK DETECTED: {value}"
        )

    # Confirm masked content is present
    assert b"[PERSON_1]" in outbound_data
    assert b"[EMAIL_1]" in outbound_data
