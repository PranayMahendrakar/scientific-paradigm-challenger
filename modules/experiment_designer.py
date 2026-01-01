"""Experiment Designer - Design paradigm-testing experiments"""
from .base import LlamaClient
class ExperimentDesigner:
    def __init__(self):
        self.client = LlamaClient()
        self.system_prompt = "Expert in crucial experiment design."
    def design_experiment(self, hypothesis: str, competing_theories: str = "") -> str:
        return self.client.generate(f"Design crucial experiment:\nHypothesis: {hypothesis}\nCompeting: {competing_theories}\nSpecify: 1. Experimental Setup 2. Controls 3. Measurements 4. Predicted Outcomes 5. Decision Criteria 6. Feasibility 7. Resources 8. Timeline", self.system_prompt)
