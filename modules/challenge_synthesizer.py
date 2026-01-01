"""Challenge Synthesizer - Synthesize comprehensive challenges"""
from .base import LlamaClient
class ChallengeSynthesizer:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in synthesizing scientific challenges."
    def synthesize_challenge(self, paradigm: str) -> str:
        return self.client.generate(f"Synthesize challenge to: {paradigm}\nProvide: 1. Challenge Summary 2. Key Arguments 3. Evidence Compiled 4. Alternative Offered 5. Implications 6. Response Anticipation 7. Research Agenda 8. Call to Action", self.system_prompt)
