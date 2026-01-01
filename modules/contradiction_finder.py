"""Contradiction Finder - Find contradictions in scientific frameworks"""
from .base import LlamaClient
class ContradictionFinder:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in logical analysis of scientific theories."
    def find_contradictions(self, framework: str) -> str:
        return self.client.generate(f"Find contradictions in: {framework}\nDiscover: 1. Internal Contradictions 2. Cross-Theory Conflicts 3. Empirical Anomalies 4. Logical Tensions 5. Scope Limitations 6. Resolution Attempts 7. Implications 8. New Directions", self.system_prompt)
