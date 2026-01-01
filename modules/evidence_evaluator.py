"""Evidence Evaluator - Evaluate evidence for/against paradigms"""
from .base import LlamaClient
class EvidenceEvaluator:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in evidence evaluation and scientific methodology."
    def evaluate_evidence(self, claim: str, evidence: str) -> str:
        return self.client.generate(f"Evaluate evidence:\nClaim: {claim}\nEvidence: {evidence}\nAssess: 1. Evidence Quality 2. Relevance 3. Replication 4. Alternative Explanations 5. Statistical Rigor 6. Biases 7. Gaps 8. Conclusion", self.system_prompt)
