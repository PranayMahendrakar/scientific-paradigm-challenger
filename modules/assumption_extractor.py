"""Assumption Extractor - Extract fundamental assumptions from scientific fields"""
from .base import LlamaClient
class AssumptionExtractor:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in philosophy of science and epistemology."
    def extract(self, field: str) -> str:
        return self.client.generate(f"Extract fundamental assumptions in: {field}\nIdentify: 1. Explicit Assumptions 2. Implicit Assumptions 3. Methodological Assumptions 4. Ontological Assumptions 5. Historical Origins 6. Supporting Evidence 7. Alternative Views 8. Challenge Potential", self.system_prompt)
