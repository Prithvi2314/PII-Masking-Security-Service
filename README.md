# PII Masking & Security Service

## Project Overview

The PII Masking & Security Service is a Python-based application designed to detect and mask Personally Identifiable Information (PII) before sensitive text is sent to external Large Language Models (LLMs).

It replaces sensitive information with unique placeholder tokens and securely stores the original values in an encrypted SQLite database. Authorized reviewers can restore the original information when required.

## Key Features

- **PII Detection:** Detects personal names, email addresses, phone numbers, SSNs, account numbers, addresses, and dollar amounts.
- **Automatic Masking:** Replaces detected PII with placeholders such as `[PERSON_1]` and `[EMAIL_1]`.
- **Encrypted Storage:** Stores original PII mappings in an encrypted SQLite database.
- **Document-Specific Mapping:** Maintains mappings using document IDs.
- **LLM Interceptor:** Prepares masked payloads for simulated LLM completion and embedding requests.
- **Reviewer Access:** Supports authorized restoration of masked information.
- **Streamlit Interface:** Provides a simple interface to mask and restore text.
- **Automated Testing:** Includes tests for masking, encryption, storage, authorization, and outbound payload security.

## Technologies Used

- Python
- Streamlit
- SQLite
- Cryptography (Fernet)
- Pytest

## Project Structure

```text
PII-Masking-Security-Service/
│
├── app.py
├── masker.py
├── storage.py
├── security.py
├── interceptor.py
├── reviewer.py
├── MASKER_LIMITATIONS.md
├── requirements.txt
├── pytest.ini
├── README.md
│
├── sample_documents/
├── tests/
│   ├── test_storage.py
│   ├── test_masker_storage.py
│   ├── test_security.py
│   ├── test_encrypted_storage.py
│   ├── test_outbound_security.py
│   ├── test_interceptor.py
│   └── test_reviewer.py
│
└──data/  (created automatically at runtime; not committed)
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Prithvi2314/PII-Masking-Security-Service.git
cd PII-Masking-Security-Service
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal to use the application.

## Run Automated Tests

Run all project tests:

```bash
python -m pytest -v
```

The test suite checks:

- Mapping storage and retrieval
- PII masking and restoration
- Encryption and decryption
- Encrypted database storage
- Outbound payload protection
- LLM and embedding interceptor preparation
- Reviewer authorization

## Security Considerations

- Original PII mappings are encrypted before database storage.
- The encryption key and database are stored locally.
- Sensitive data and encryption keys should never be committed to GitHub.
- Reviewer restoration requires an authorization check.
- Outbound interceptor examples prepare masked request payloads; they do not currently make actual external LLM API calls.

## Limitations

This project uses pattern-based detection and may not identify every possible PII format or context. Reviewer authorization is a basic prototype check, not a production-grade identity and access management system.

For additional details, see [MASKER_LIMITATIONS.md](MASKER_LIMITATIONS.md).

## Project Status

Developed as a prototype demonstrating PII detection, masking, encrypted mapping storage, outbound payload protection, and controlled restoration.


## Project Demonstration

Watch the working demonstration of the PII Masking & Security Service.

Video Demo: https://github.com/user-attachments/assets/237396bb-1f90-43cc-9bc0-c7a5d79fd062

The demonstration covers:
- PII detection and masking.
- Encrypted mapping workflow.
- Masked LLM and embedding payload preparation.
- Authorized data restoration.
- Application functionality.
