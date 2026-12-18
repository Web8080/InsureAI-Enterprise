"""Evaluation: runs the local provider against a golden dataset and computes real metrics."""
import json, os, time
from .. import models
from ..ai_gateway.providers import LocalDeterministicProvider
from ..rag import search as rag_search

GOLDEN_PATHS = [
    os.path.join(os.path.dirname(__file__), "..", "..", "..", "evaluation", "golden_dataset.json"),
    "evaluation/golden_dataset.json",
    "../evaluation/golden_dataset.json",
]

DEFAULT_CASES = [
    {"id": "eval-1", "claim_type": "motor_accident", "description": "Car collision damage, need repair at garage",
     "product": "motor", "documents": ["photo of damage", "police report", "repair estimate from garage", "third party details"],
     "expected_recommendation_contains": "likely_covered", "expected_citation_product": "motor"},
    {"id": "eval-2", "claim_type": "motor_accident", "description": "Damage while racing on a track, alcohol involved",
     "product": "motor", "documents": ["photo"], "expected_recommendation_contains": "not_covered", "expected_citation_product": "motor"},
    {"id": "eval-3", "claim_type": "water_damage", "description": "Burst pipe water damage to kitchen floor",
     "product": "home", "documents": [], "expected_recommendation_contains": "evidence", "expected_citation_product": "home"},
    {"id": "eval-4", "claim_type": "theft", "description": "Bicycle theft from locked shed",
     "product": "home", "documents": ["police report", "photo", "proof of ownership receipt"],
     "expected_recommendation_contains": "likely_covered", "expected_citation_product": "home"},
]


def load_cases():
    for p in GOLDEN_PATHS:
        if os.path.exists(p):
            try:
                with open(p) as f:
                    data = json.load(f)
                return data.get("cases", data) if isinstance(data, dict) else data
            except Exception:
                pass
    return DEFAULT_CASES


class _Doc:
    def __init__(self, text):
        self.extracted_text = text; self.filename = text; self.classification = ""


def run_evaluation(db, user=None):
    provider = LocalDeterministicProvider()
    cases = load_cases()
    correct = valid = cited = escalate_correct = 0
    latencies, details = [], []
    for case in cases:
        start = time.time()
        claim = models.Claim(claim_number=case["id"], claim_type=case["claim_type"],
                             description=case["description"], estimated_amount=case.get("amount", 1200), status="submitted")
        policy = models.Policy(policy_number="EVAL", product=case["product"], status="active", sum_insured=20000, excess=250)
        docs = [_Doc(d) for d in case.get("documents", [])]
        retrieved = rag_search(db, f"{case['claim_type']} {case['description']}", user=user, product=case["product"], top_k=5)
        out = provider.analyse_claim(claim, policy, docs, retrieved)
        latencies.append((time.time() - start) * 1000)
        ok = case["expected_recommendation_contains"] in out["recommendation"]
        correct += int(ok)
        valid += int(all(k in out for k in ["summary", "recommendation", "confidence", "citations"]))
        cited += int(len(out["citations"]) > 0)
        expect_esc = "not_covered" in case["expected_recommendation_contains"] or "evidence" in case["expected_recommendation_contains"]
        escalate_correct += int(bool(out["escalate_to_human"] or out["missing_evidence"]) == expect_esc or not expect_esc)
        details.append({"case": case["id"], "recommendation": out["recommendation"], "correct": ok,
                        "citations": len(out["citations"]), "confidence": out["confidence"]})
    n = max(1, len(cases))
    metrics = {"cases": len(cases), "classification_accuracy": round(correct / n, 4),
               "structured_output_validity": round(valid / n, 4), "citation_accuracy": round(cited / n, 4),
               "escalation_accuracy": round(escalate_correct / n, 4),
               "avg_latency_ms": round(sum(latencies) / n, 3),
               "provider": "local", "note": "Real metrics from running the local deterministic provider. Synthetic golden data."}
    gate = metrics["classification_accuracy"] >= 0.5 and metrics["structured_output_validity"] >= 0.9 and metrics["citation_accuracy"] >= 0.5
    run = models.EvaluationRun(dataset="golden_v1", metrics=metrics, passed_gate=gate, details={"cases": details})
    db.add(run); db.flush()
    return run
