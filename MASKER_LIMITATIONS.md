# PII Masking Service – Limitations

## 1. Overview
This project uses Python regular expressions to identify and mask Personally Identifiable Information (PII) before data is sent to external services such as Large Language Models (LLMs).

## 2. Supported PII Types
The current implementation can detect:
- Person names following common labels such as Client, Customer, Investor, and Name.
- Email addresses.
- Indian mobile phone numbers.
- Social Security Numbers (SSNs) in the XXX-XX-XXXX format.
- Account numbers in the AC-XXXX format.
- Dollar amounts.
- Addresses with common street suffixes such as Street, Road, Avenue, and Lane.

## 3. Known Limitations

### Name Detection
- Names without common labels may not always be detected.
- Some names may be missed depending on capitalization and formatting.
- Common words that resemble names may produce false positives.

### Phone Number Detection
- The current pattern primarily supports Indian mobile numbers.
- International phone number formats may not be detected.

### Address Detection
- Only selected street formats are supported.
- Complex addresses, apartment numbers, and postal codes may be missed.

### Account Number Detection
- The current implementation recognizes account numbers beginning with AC-.
- Other account number formats may not be detected.

### Financial Information
- Dollar amounts are detected, but other currencies such as INR, EUR, and GBP are not fully supported.
- Financial context is not independently verified.

### General Detection Limitations
- Regular expressions cannot understand context like advanced NLP models.
- Unusual formatting, spelling errors, and obfuscated information may bypass detection.
- False positives and false negatives are possible.

## 4. Security Limitations
- Encryption keys are currently stored locally for development purposes.
- Production deployment requires secure key management.
- Access control and authentication should be added before production use.
- The current outbound security test uses a simulated request and does not prove that every real external API call is protected.

## 5. Future Improvements
- Integrate advanced NLP-based PII detection.
- Support international phone numbers and multiple currencies.
- Improve address and person-name recognition.
- Add authentication and role-based access control.
- Use a dedicated secrets manager or secure key-management service.
- Integrate masking wrappers with actual LLM and embedding APIs.
- Expand automated security and edge-case testing.

## 6. Conclusion
This project provides a development-stage PII masking and encrypted mapping solution. It demonstrates basic PII detection, reversible masking, encrypted SQLite storage, and simulated outbound payload verification. Further improvements are required before production deployment.