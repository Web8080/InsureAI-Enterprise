"""Model providers. LocalDeterministicProvider does real rule-based extractive analysis.
Remote providers are stubs behind env keys and raise clear not-configured errors, never fake output."""
import re
from ..config import get_settings


class ProviderNotConfigured(Exception):
    pass


COVER_WORDS = ["covered", "cover includes", "we will pay", "insured", "benefit", "repair", "replacement"]
EXCLUDE_WORDS = ["excluded", "not covered", "we will not pay", "exclusion", "does not cover"]
EVIDENCE_RULES = {
    "motor_accident": ["photo", "police", "repair estimate", "third party"],
    "theft": ["police", "photo", "proof of ownership", "receipt"],
    "water_damage": ["photo", "plumber", "invoice"],
    "fire": ["photo", "fire report", "inventory"],
    "illness": ["medical", "doctor", "hospital"],
    "travel_delay": ["booking", "receipt", "airline"],
    "default": ["photo", "supporting document"],
}


class LocalDeterministicProvider:
    name = "local"
    model = "local-deterministic-v1"
    cost_per_1k = 0.0  # local provider, cost 0, labelled as such

    def analyse_claim(self, claim, policy, documents, retrieved):
        desc = (claim.description or "").lower()
        doc_text = " ".join((d.extracted_text or "") + " " + (d.filename or "") + " " + (d.classification or "")
                            for d in documents).lower()
        # Coverage matching against retrieved clauses
        cover_hits, exclude_hits, citations = [], [], []
        for r in retrieved:
            t = r["text"].lower()
            relevant = any(w in desc or w in t for w in ["accident", "collision", "damage", "theft", "fire", "water", "illness", "delay", "repair"])
            if any(w in t for w in EXCLUDE_WORDS) and any(w in desc for w in ["racing", "alcohol", "deliberate", "wear and tear", "unattended"]):
                exclude_hits.append(r)
            elif any(w in t for w in COVER_WORDS) and relevant:
                cover_hits.append(r)
            citations.append({"document_id": r["document_id"], "title": r["title"], "section": r["section"],
                              "citation": r["citation"], "score": r["score"]})
        # Missing evidence
        required = EVIDENCE_RULES.get(claim.claim_type, EVIDENCE_RULES["default"])
        missing = [e for e in required if e.split()[0] not in doc_text]
        # Risk signals, probabilistic language only
        signals = []
        if claim.estimated_amount and policy and policy.sum_insured and claim.estimated_amount > 0.5 * policy.sum_insured:
            signals.append({"signal": "high_value_relative_to_sum_insured", "score": 0.6,
                            "explanation": "Estimated amount is a large share of sum insured. This raises the probability that closer review is worthwhile."})
        if not documents:
            signals.append({"signal": "no_supporting_documents", "score": 0.5,
                            "explanation": "No documents supplied yet, which increases uncertainty."})
        if re.search(r"\b(urgent|immediately|no questions)\b", desc):
            signals.append({"signal": "pressure_language", "score": 0.35,
                            "explanation": "Pressure language slightly raises the probability of a rushed or inconsistent account."})
        if policy and policy.status != "active":
            signals.append({"signal": "policy_not_active", "score": 0.8,
                            "explanation": "Policy is not active, which materially affects cover."})
        risk = round(min(0.95, sum(s["score"] for s in signals) / max(1, len(signals)) if signals else 0.1), 3)
        if exclude_hits:
            recommendation, confidence = "likely_not_covered_refer_human", 0.62
        elif cover_hits and not missing:
            recommendation, confidence = "likely_covered_recommend_approval_review", 0.78
        elif cover_hits:
            recommendation, confidence = "likely_covered_request_missing_evidence", 0.66
        else:
            recommendation, confidence = "insufficient_evidence_escalate_human", 0.45
        escalate = confidence < 0.6 or risk >= 0.6 or recommendation.startswith("likely_not")
        summary = (f"Local deterministic analysis for {claim.claim_type} claim. "
                   f"{len(cover_hits)} supporting clause(s), {len(exclude_hits)} possible exclusion clause(s), "
                   f"{len(missing)} missing evidence item(s). AI recommends, a human decides.")
        return {"summary": summary, "recommendation": recommendation, "confidence": confidence,
                "coverage_clauses": [c["citation"] for c in citations],
                "citations": citations, "missing_evidence": missing,
                "risk_signals": signals, "risk_score": risk, "escalate_to_human": escalate,
                "provider": "local", "provider_label": "Local deterministic provider (no external model, cost 0)",
                "suggested_amount": round(min(claim.estimated_amount or 0,
                                              (policy.sum_insured if policy else claim.estimated_amount or 0)), 2)}

    def classify_document(self, text, filename=""):
        t = (text + " " + filename).lower()
        rules = [("police_report", ["police", "crime reference"]), ("repair_estimate", ["estimate", "garage", "repair"]),
                 ("medical_report", ["medical", "doctor", "hospital", "diagnosis"]),
                 ("invoice", ["invoice", "total due", "vat"]), ("photo_evidence", ["photo", "image", ".jpg", ".png"]),
                 ("policy_wording", ["policy wording", "section", "exclusion"]),
                 ("proof_of_ownership", ["receipt", "proof of purchase", "serial"])]
        for label, words in rules:
            if any(w in t for w in words):
                return {"classification": label, "confidence": 0.8}
        return {"classification": "general_document", "confidence": 0.4}

    def chat_answer(self, question, retrieved):
        if not retrieved:
            return {"answer": "I could not find a relevant policy clause for that question. A member of the team can help further.",
                    "citations": [], "confidence": 0.3, "escalate_to_human": True}
        top = retrieved[0]
        snippet = top["text"].strip().replace("\n", " ")[:420]
        return {"answer": f"Based on {top['citation']}: {snippet}",
                "citations": [{"document_id": r["document_id"], "title": r["title"], "section": r["section"],
                               "citation": r["citation"], "score": r["score"]} for r in retrieved],
                "confidence": round(min(0.9, 0.45 + top["score"]), 3), "escalate_to_human": top["score"] < 0.15}


class _StubProvider:
    name = "stub"; model = "unconfigured"; cost_per_1k = 0.0
    def __init__(self, key_attr, env_name):
        self.key_attr, self.env_name = key_attr, env_name
    def _check(self):
        if not getattr(get_settings(), self.key_attr, ""):
            raise ProviderNotConfigured(f"{self.name} provider is not configured. Set {self.env_name} to enable it. No response was generated.")
        raise ProviderNotConfigured(f"{self.name} provider integration is a documented stub in this build. Use AI_PROVIDER=local.")


class OpenAIProvider(_StubProvider):
    name = "openai"; model = "gpt-4o-mini"
    def __init__(self): super().__init__("openai_api_key", "OPENAI_API_KEY")
    def analyse_claim(self, *a): self._check()
    def chat_answer(self, *a): self._check()


class AnthropicProvider(_StubProvider):
    name = "anthropic"; model = "claude-sonnet"
    def __init__(self): super().__init__("anthropic_api_key", "ANTHROPIC_API_KEY")
    def analyse_claim(self, *a): self._check()
    def chat_answer(self, *a): self._check()


class AzureOpenAIProvider(_StubProvider):
    name = "azure"; model = "azure-gpt-4o"
    def __init__(self): super().__init__("azure_openai_key", "AZURE_OPENAI_API_KEY")
    def analyse_claim(self, *a): self._check()
    def chat_answer(self, *a): self._check()


class SelfHostedProvider(_StubProvider):
    name = "self_hosted"; model = "self-hosted-llm"
    def __init__(self): super().__init__("self_hosted_url", "SELF_HOSTED_MODEL_URL")
    def analyse_claim(self, *a): self._check()
    def chat_answer(self, *a): self._check()


PROVIDERS = {"local": LocalDeterministicProvider, "openai": OpenAIProvider, "anthropic": AnthropicProvider,
             "azure": AzureOpenAIProvider, "self_hosted": SelfHostedProvider}


def get_provider(name=None):
    name = (name or get_settings().ai_provider or "local").lower()
    cls = PROVIDERS.get(name)
    if not cls:
        raise ProviderNotConfigured(f"Unknown AI provider {name}")
    return cls()
