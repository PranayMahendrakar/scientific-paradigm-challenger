#!/usr/bin/env python3
"""Autonomous Scientific Paradigm Challenger - Author: Pranay M"""
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich.markdown import Markdown
from modules import *

console = Console()

def main():
    console.print(Panel("🔬 AUTONOMOUS SCIENTIFIC PARADIGM CHALLENGER 🔬\nQuestioning Scientific Foundations", style="bold red"))
    mods = [("Assumption Extraction", AssumptionExtractor()), ("Paradigm Analysis", ParadigmAnalyzer()),
            ("Contradiction Finding", ContradictionFinder()), ("Alternative Generation", AlternativeGenerator()),
            ("Evidence Evaluation", EvidenceEvaluator()), ("Blind Spot Detection", BlindSpotDetector()),
            ("Revolution Prediction", RevolutionPredictor()), ("Cross-Field Connection", CrossFieldConnector()),
            ("Experiment Design", ExperimentDesigner()), ("Challenge Synthesis", ChallengeSynthesizer())]
    while True:
        table = Table(title="Challenger Modules")
        for i,(n,_) in enumerate(mods,1): table.add_row(str(i),n)
        table.add_row("0","Exit")
        console.print(table)
        c = Prompt.ask("Select", choices=[str(i) for i in range(len(mods)+1)])
        if c == "0": break
        query = Prompt.ask("Scientific field/theory")
        m = mods[int(c)-1][1]
        result = m.extract(query) if hasattr(m,'extract') else m.analyze_paradigm(query) if hasattr(m,'analyze_paradigm') else m.find_contradictions(query) if hasattr(m,'find_contradictions') else m.generate_alternative(query) if hasattr(m,'generate_alternative') else m.evaluate_evidence(query,"available") if hasattr(m,'evaluate_evidence') else m.detect_blind_spots(query) if hasattr(m,'detect_blind_spots') else m.predict_revolution(query) if hasattr(m,'predict_revolution') else m.connect_fields(query,"related") if hasattr(m,'connect_fields') else m.design_experiment(query) if hasattr(m,'design_experiment') else m.synthesize_challenge(query)
        console.print(Panel(Markdown(result), title=mods[int(c)-1][0], border_style="red"))

if __name__ == "__main__": main()
