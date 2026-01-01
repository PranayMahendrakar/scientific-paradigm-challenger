"""Cross Field Connector - Connect insights across fields"""
from .base import LlamaClient
class CrossFieldConnector:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in interdisciplinary connections."
    def connect_fields(self, field1: str, field2: str) -> str:
        return self.client.generate(f"Connect fields:\nField 1: {field1}\nField 2: {field2}\nIdentify: 1. Shared Concepts 2. Methodological Transfers 3. Analogies 4. Joint Problems 5. Complementary Strengths 6. Synthesis Potential 7. Collaboration Opportunities 8. New Questions", self.system_prompt)
