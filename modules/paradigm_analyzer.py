"""Paradigm Analyzer - Analyze scientific paradigms"""
from .base import LlamaClient
class ParadigmAnalyzer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in paradigm analysis and scientific revolutions."
    def analyze_paradigm(self, paradigm: str) -> str:
        return self.client.generate(f"Analyze paradigm: {paradigm}\nExamine: 1. Core Tenets 2. Exemplars 3. Methods 4. Success Criteria 5. Anomalies 6. Competing Paradigms 7. Historical Context 8. Revolution Potential", self.system_prompt)
