from masker import PIIMasker


class LLMInterceptor:

    def __init__(self):
        self.masker = PIIMasker()

    def prepare_completion_request(self, document_id, text):

        masked_text = self.masker.mask_text(
            document_id, text
        )

        return {
            "model": "test-model",
            "messages": [
                {
                    "role": "user",
                    "content": masked_text
                }
            ]
        }

    def prepare_embedding_request(self, document_id, text):

        masked_text = self.masker.mask_text(
            document_id, text
        )

        return {
            "model": "test-embedding-model",
            "input": masked_text
        }
    