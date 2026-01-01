"""Alternative Generator - Generate alternative theoretical frameworks"""
from .base import LlamaClient
class AlternativeGenerator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in creative scientific theory generation."
    def generate_alternative(self, current_theory: str) -> str:
        return self.client.generate(f"Generate alternative to: {current_theory}\nCreate: 1. Alternative Framework 2. Different Assumptions 3. Novel Predictions 4. Explanatory Power 5. Testable Differences 6. Advantages 7. Disadvantages 8. Development Path", self.system_prompt)
