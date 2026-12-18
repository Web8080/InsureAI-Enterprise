"""Document classification dataset preparation. Runs locally, no GPU, no external calls.
Steps: dedup, PII scrub, quality filter, instruction formatting, train/val/test split."""
import hashlib, json, os, random, re

LABELS = {
    "police_report": ["Police report. Crime reference SYN-{n}. Officer attended the scene of the collision."],
    "repair_estimate": ["Garage repair estimate. Labour and parts total GBP {n}. Bumper and panel repair."],
    "medical_report": ["Medical report. Doctor diagnosis after hospital visit. Patient recovering."],
    "invoice": ["Invoice. Total due GBP {n}. VAT included. Payment terms 30 days."],
    "photo_evidence": ["Photo evidence of vehicle damage, front panel and wheel arch visible."],
    "proof_of_ownership": ["Receipt. Proof of purchase. Serial number SYN{n}. Item bought last year."],
}


def scrub_pii(text):
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL]", text)
    text = re.sub(r"\b(?:\+44|0)\d{10}\b", "[PHONE]", text)
    text = re.sub(r"\b[A-CEGHJ-PR-TW-Z]{2}\d{6}[A-D]\b", "[NI]", text)
    text = re.sub(r"\b(?:\d[ -]?){13,16}\b", "[CARD]", text)
    return text


def build_raw(n_per_label=40, seed=7):
    rng = random.Random(seed)
    rows = []
    for label, templates in LABELS.items():
        for i in range(n_per_label):
            text = templates[i % len(templates)].format(n=rng.randint(100, 9999))
            rows.append({"text": text, "label": label, "synthetic": True})
    rows.append(dict(rows[0]))  # deliberate duplicate to prove dedup
    rows.append({"text": "x", "label": "invoice", "synthetic": True})  # low quality, filtered
    return rows


def prepare(rows=None, out_dir=None):
    rows = rows if rows is not None else build_raw()
    seen, clean = set(), []
    for r in rows:
        text = scrub_pii(r["text"].strip())
        if len(text) < 20:
            continue  # quality filter
        h = hashlib.sha256(text.lower().encode()).hexdigest()
        if h in seen:
            continue  # dedup
        seen.add(h)
        clean.append({"text": text, "label": r["label"], "synthetic": True,
                      "instruction": "Classify this insurance document.",
                      "input": text, "output": r["label"]})
    rng = random.Random(11)
    rng.shuffle(clean)
    n = len(clean)
    train, val, test = clean[:int(n * 0.7)], clean[int(n * 0.7):int(n * 0.85)], clean[int(n * 0.85):]
    result = {"train": train, "val": val, "test": test,
              "stats": {"raw": len(rows), "clean": n, "train": len(train), "val": len(val), "test": len(test)}}
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        for name in ("train", "val", "test"):
            with open(os.path.join(out_dir, f"{name}.jsonl"), "w") as f:
                for row in result[name]:
                    f.write(json.dumps(row) + "\n")
        with open(os.path.join(out_dir, "stats.json"), "w") as f:
            json.dump(result["stats"], f, indent=2)
    return result


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "data")
    print(prepare(out_dir=out)["stats"])
