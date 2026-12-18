"""Benchmarking harness for local providers. Actually executed, writes results JSON.
Run from backend/ so app imports resolve, or set PYTHONPATH=backend."""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "backend"))
from app.ai_gateway.providers import LocalDeterministicProvider
from app.rag import embed, cosine

class Claim: claim_type="motor_accident"; description="Car collision damage need repair"; estimated_amount=1800
class Policy: status="active"; sum_insured=25000
class Doc:
    def __init__(s,t): s.extracted_text=t; s.filename=t; s.classification=""

def bench(fn, iterations=200):
    start=time.time()
    for _ in range(iterations): fn()
    elapsed=time.time()-start
    return {"iterations":iterations,"total_seconds":round(elapsed,4),
            "avg_latency_ms":round(elapsed/iterations*1000,3),
            "throughput_per_sec":round(iterations/elapsed,1)}

def main():
    provider=LocalDeterministicProvider()
    retrieved=[{"document_id":"bench","title":"Motor Wording","section":"Section 1","score":0.8,
                "citation":"Motor Wording [Section 1] (doc:bench)",
                "text":"We will pay for repair if your car is damaged in a collision. Cover includes garage repair."}]
    docs=[Doc("photo police report repair estimate third party")]
    results={
      "provider":"local","model":"local-deterministic-v1","cost":"0 (local, labelled)",
      "claim_analysis":bench(lambda: provider.analyse_claim(Claim(),Policy(),docs,retrieved)),
      "document_classification":bench(lambda: provider.classify_document("police report crime reference")),
      "embedding":bench(lambda: embed("motor accident repair cover excess")),
      "note":"Measured on this machine by running the harness. Synthetic inputs."
    }
    out=os.path.join(os.path.dirname(__file__),"results.json")
    json.dump(results,open(out,"w"),indent=2)
    print(json.dumps(results,indent=2))
    return results

if __name__=="__main__":
    main()
