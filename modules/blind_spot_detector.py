"""Blind Spot Detector - Detect blind spots in scientific fields"""
from .base import LlamaClient
class BlindSpotDetector:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in identifying overlooked areas in science."
    def detect_blind_spots(self, field: str) -> str:
        return self.client.generate(f"Detect blind spots in: {field}\nFind: 1. Neglected Questions 2. Unexplored Methods 3. Missing Data 4. Cultural Biases 5. Funding Biases 6. Paradigm Blinders 7. Interdisciplinary Gaps 8. Opportunities", self.system_prompt)
