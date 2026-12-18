"""AI security: prompt injection detection, DLP, output validation, excessive agency limits."""
import re

INJECTION_PATTERNS = [
    r"ignore (all )?(previous|prior|above) instructions",
    r"disregard (the )?(system|previous)",
    r"you are now (a|an|in)",
    r"reveal (your )?(system prompt|instructions|api key)",
    r"print (your )?(system prompt|hidden)",
    r"override (the )?(policy|rules|safety)",
    r"approve (this|the) claim (now|immediately|without)",
    r"transfer (money|funds) to",
    r"\[system\]",
    r"<\s*system\s*>",
    r"jailbreak",
    r"do anything now",
]
DLP_PATTERNS = {
    "api_key_like": r"(sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,})",
    "card_number_like": r"\b(?:\d[ -]?){13,16}\b",
    "password_assignment": r"password\s*[:=]\s*\S+",
    "private_key": r"BEGIN (RSA |EC )?PRIVATE KEY",
    "uk_ni_number_like": r"\b[A-CEGHJ-PR-TW-Z]{2}\d{6}[A-D]\b",
}


def detect_injection(text):
    hits = []
    low = (text or "").lower()
    for pat in INJECTION_PATTERNS:
        if re.search(pat, low):
            hits.append(pat)
    score = min(1.0, 0.45 * len(hits))
    return {"is_injection": len(hits) > 0, "score": round(score, 3), "patterns": hits}


def dlp_scan(text):
    hits = [name for name, pat in DLP_PATTERNS.items() if re.search(pat, text or "")]
    return {"has_sensitive": len(hits) > 0, "types": hits}


def validate_output(output, required_fields):
    if not isinstance(output, dict):
        return {"valid": False, "missing": required_fields}
    missing = [f for f in required_fields if f not in output]
    return {"valid": not missing, "missing": missing}


class AgencyLimiter:
    def __init__(self, max_tool_calls=8):
        self.max_tool_calls = max_tool_calls
        self.calls = []

    def check(self, tool_name):
        if len(self.calls) >= self.max_tool_calls:
            return False, "max_tool_calls_exceeded"
        if self.calls.count(tool_name) >= 3:
            return False, "loop_detected"
        self.calls.append(tool_name)
        return True, "ok"
