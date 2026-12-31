
import re
from storage import MappingStorage


class PIIMasker:

    def __init__(self):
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
            r'\b(?:Client|Customer|Investor|Name|For)[ \t]*:[ \t]*'
            r'([A-Z][a-z]+(?:[ \t]+[A-Z][a-z]+){1,2})'
        )

        detected_names = []

        for match in re.finditer(name_pattern, text):
            name = match.group(1)
            detected_names.append(name)

            findings.append({
                "start": match.start(1),
                "end": match.end(1),
                "type": "PERSON",
                "value": name
            })

        # Detect repeated occurrences of names already identified
        for name in set(detected_names):

            name_pattern = re.compile(
                r'(?<!\w)' + re.escape(name) + r'(?!\w)'
            )

            for match in name_pattern.finditer(text):
                findings.append({
                    "start": match.start(),
                    "end": match.end(),
                    "type": "PERSON",
                    "value": match.group()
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
        name_tokens = {}

        masked_text = ""
        last_position = 0

        for item in findings:

            entity_type = item["type"]
            value = item["value"]

            # Reuse the same token for repeated names
            if entity_type == "PERSON" and value in name_tokens:
                token = name_tokens[value]

            else:
                counters[entity_type] = counters.get(entity_type, 0) + 1

                token = f"[{entity_type}_{counters[entity_type]}]"

                mapping[token] = value

                if entity_type == "PERSON":
                    name_tokens[value] = token

            masked_text += text[last_position:item["start"]]
            masked_text += token

            last_position = item["end"]

        masked_text += text[last_position:]

        self.storage.save_mapping(document_id, mapping)

        return masked_text

    def unmask_text(self, document_id, masked_text):

        mapping = self.storage.get_mapping(document_id)

        for token, original_value in mapping.items():
            masked_text = masked_text.replace(token, original_value)

        return masked_text
