from masker import PIIMasker


class Reviewer:

    def __init__(self):
        self.masker = PIIMasker()

    def unmask_for_reviewer(
        self, document_id, masked_text, authorized=False
    ):

        if not authorized:
            raise PermissionError(
                "Access denied. Reviewer authorization required."
            )

        return self.masker.unmask_text(
            document_id, masked_text
        )