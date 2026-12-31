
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
    SSN: 987-65-4321
    Account: AC-99120
    Address: 123 Main Street
    Investment amount: $25,000

    Jane Smith is a customer.
    """

    # Prepare completion request
    llm_request = interceptor.prepare_completion_request(
        "pytest-interceptor-llm-001", original_text
    )

    # Prepare embedding request
    embedding_request = interceptor.prepare_embedding_request(
        "pytest-interceptor-embedding-001", original_text
    )

    # Serialize both requests
    outbound_data = json.dumps({
        "llm_request": llm_request,
        "embedding_request": embedding_request
    }).encode("utf-8")

    # Check that original PII is absent
    sensitive_values = [
        "Jane Smith",
        "jane@gmail.com",
        "9876543210",
        "987-65-4321",
        "AC-99120",
        "123 Main Street",
        "$25,000"
    ]

    for value in sensitive_values:
        assert value.encode("utf-8") not in outbound_data, (
            f"PII LEAK DETECTED: {value}"
        )

    # Confirm masked tokens are present
    expected_tokens = [
        b"[PERSON_1]",
        b"[EMAIL_1]",
        b"[PHONE_1]",
        b"[SSN_1]",
        b"[ACCOUNT_1]",
        b"[ADDRESS_1]",
        b"[DOLLAR_1]"
    ]

    for token in expected_tokens:
        assert token in outbound_data, (
            f"Expected masked token missing: {token.decode()}"
        )

    # Confirm repeated names use the same token
    assert outbound_data.count(b"[PERSON_1]") >= 4
