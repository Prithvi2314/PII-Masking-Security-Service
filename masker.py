
import re
from storage import MappingStorage


class PIIMasker:

    def __init__(self):
        # Use SQLite for persistent mapping storage
        self.storage = MappingStorage()

    def detect_pii(self, text):

        patterns = {
            "EMAIL": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b',

            "PHONE": r'(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)',

            "SSN": r'\b\d{3}-\d{2}-\d{4}\b',

            "ACCOUNT": r'\bAC-\d{4,}\b',

            "DOLLAR": r'\$\s?\d[\d,]*(?:\.\d{2})?',

            "ADDRESS": r'\b\d{1,5}\s+[A-Za-z ]+\s(?:Street|St|Road|Rd|Avenue|Ave|Lane|Ln)\b'
        }

        findings = []

        for entity_type, pattern in patterns.items():

            for match in re.finditer(pattern, text, re.IGNORECASE):

                findings.append({
                    "start": match.start(),
                    "end": match.end(),
                    "type": entity_type,
                    "value": match.group()
                })

        # Detect names after common labels
        name_pattern = (
            r'\b(?:Client|Customer|Investor|Name|For)\s*:\s*'
            r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,2})'
        )

        for match in re.finditer(name_pattern, text):

            findings.append({
                "start": match.start(1),
                "end": match.end(1),
                "type": "PERSON",
                "value": match.group(1)
            })

        # Resolve overlapping detections
        findings.sort(
            key=lambda x: (x["start"], -(x["end"] - x["start"]))
        )

        resolved = []

        for item in findings:

            if not resolved or item["start"] >= resolved[-1]["end"]:
                resolved.append(item)

            elif (
                item["end"] - item["start"]
            ) > (
                resolved[-1]["end"] - resolved[-1]["start"]
            ):
                resolved[-1] = item

        return resolved

    def mask_text(self, document_id, text):

        findings = self.detect_pii(text)

        mapping = {}
        counters = {}

        masked_text = ""
        last_position = 0

        for item in findings:

            entity_type = item["type"]

            counters[entity_type] = counters.get(entity_type, 0) + 1

            token = f"[{entity_type}_{counters[entity_type]}]"

            mapping[token] = item["value"]

            masked_text += text[last_position:item["start"]]
            masked_text += token

            last_position = item["end"]

        masked_text += text[last_position:]

        # Save mapping in SQLite
        self.storage.save_mapping(document_id, mapping)

        return masked_text

    def unmask_text(self, document_id, masked_text):

        # Retrieve mapping from SQLite
        mapping = self.storage.get_mapping(document_id)

        for token, original_value in mapping.items():

            masked_text = masked_text.replace(
                token,
                original_value
            )

        return masked_text
