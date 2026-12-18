"""Synthetic seed data, labelled synthetic. No real people, no real policies."""
import random
from . import models
from .config import get_settings
from .security import ROLES, hash_password
from .rag import ingest_document
from .ai_gateway import PROMPT_TEMPLATES
from .services import refresh_warehouse

SEED_USERS = [
    ("customer@example.test", "Customer", "Alex Synthetic"),
    ("claims@example.test", "Claims Handler", "Casey Handler"),
    ("manager@example.test", "Claims Manager", "Morgan Manager"),
    ("underwriter@example.test", "Underwriter", "Uma Underwriter"),
    ("fraud@example.test", "Fraud Investigator", "Fran Investigator"),
    ("service@example.test", "Customer Service", "Sam Service"),
    ("finance@example.test", "Finance", "Fay Finance"),
    ("compliance@example.test", "Compliance", "Cleo Compliance"),
    ("governance@example.test", "AI Governance", "Gia Governance"),
    ("security@example.test", "Security", "Sid Security"),
    ("data@example.test", "Data Engineer", "Dev Data"),
    ("analyst@example.test", "Data Analyst", "Ana Analyst"),
    ("admin@example.test", "System Administrator", "Ada Admin"),
    ("executive@example.test", "Executive", "Eve Executive"),
    ("auditor@example.test", "Auditor", "Audrey Auditor"),
]

KNOWLEDGE = [
    ("Motor Policy Wording", "motor", "Section 1 Accidental Damage",
     "Section 1 Accidental Damage. We will pay for repair or replacement if your car is damaged in a collision or accident. Cover includes garage repair costs after an accident, subject to your excess. Send photos of the damage, a police report if police attended, and a repair estimate."),
    ("Motor Policy Wording", "motor", "Section 2 Exclusions",
     "Section 2 Exclusions. Damage is excluded and not covered while racing, while under the influence of alcohol, or caused deliberately. We will not pay for wear and tear. This exclusion applies to track use."),
    ("Motor Policy Wording", "motor", "Section 3 Theft",
     "Section 3 Theft. Cover includes theft of your car or its parts. We will pay the market value subject to excess. Report theft to police and send the police report and proof of ownership."),
    ("Home Policy Wording", "home", "Section 1 Water Damage",
     "Section 1 Water Damage. We will pay for repair of water damage from a burst pipe or leak, including plumber costs to stop the leak. Cover includes damage to floors and contents. Send photos and the plumber invoice."),
    ("Home Policy Wording", "home", "Section 2 Theft and Contents",
     "Section 2 Theft. Cover includes theft of contents including bicycles from a locked shed or home. We will pay replacement cost subject to excess. Send police report, photos and proof of ownership or receipt."),
    ("Home Policy Wording", "home", "Section 3 Fire",
     "Section 3 Fire. We will pay for fire damage repair and contents replacement. Send photos, the fire report and an inventory of damaged items."),
    ("Life Policy Wording", "life", "Section 1 Benefit",
     "Section 1 Benefit. We will pay the sum insured on death or terminal illness as defined. Medical evidence from a doctor or hospital is required."),
    ("Health Policy Wording", "health", "Section 1 Treatment",
     "Section 1 Treatment. Cover includes private hospital treatment for illness after referral by a doctor. We will pay eligible medical costs subject to limits."),
    ("Travel Policy Wording", "travel", "Section 1 Delay and Cancellation",
     "Section 1 Delay. We will pay for travel delay costs after 12 hours, including hotel and meals, with booking confirmation and receipts from the airline."),
    ("Claims Handling Guide", "", "Evidence Standards",
     "Evidence standards. Handlers should request photos, police reports where relevant, repair estimates and invoices. AI recommends, a human decides every consequential outcome."),
]


def seed(db):
    if db.query(models.User).count() > 0:
        return False
    s = get_settings()
    rng = random.Random(42)
    for name, perms in ROLES.items():
        db.add(models.Role(name=name, permissions=perms, description=f"{name} role"))
    customers = []
    names = ["Alex Synthetic", "Priya Example", "Tom Sample", "Nia Demo", "Owen Test", "Lena Fixture"]
    for i, name in enumerate(names):
        c = models.Customer(full_name=name, email=f"customer{i+1}@example.test" if i else "customer@example.test",
                            phone=f"+44 7000 00000{i}", address=f"{i+1} Example Street, London", synthetic=True)
        db.add(c); customers.append(c)
    db.flush()
    users = {}
    for email, role, name in SEED_USERS:
        u = models.User(email=email, password_hash=hash_password(s.seed_password), full_name=name, role=role,
                        email_verified=True, customer_id=customers[0].id if role == "Customer" else None)
        db.add(u); users[email] = u
    db.flush()
    products = ["motor", "home", "life", "health", "travel"]
    policies = []
    for i in range(12):
        cust = customers[i % len(customers)]
        product = products[i % len(products)]
        p = models.Policy(policy_number=f"POL-{1000+i}", customer_id=cust.id, product=product, status="active",
                          premium=round(rng.uniform(180, 1400), 2), excess=250, sum_insured=25000,
                          start_date="2026-01-01", end_date="2027-01-01",
                          cover_details={"synthetic": True, "level": "comprehensive"}, synthetic=True)
        db.add(p); policies.append(p)
    db.flush()
    statuses = ["submitted", "triaged", "under_review", "evidence_required", "investigation", "approved", "settlement", "closed", "rejected", "draft"]
    claims = []
    for i in range(14):
        pol = policies[i % len(policies)]
        cl = models.Claim(claim_number=f"CLM-{2000+i}", customer_id=pol.customer_id, policy_id=pol.id,
                          claim_type=["motor_accident", "water_damage", "theft", "fire", "illness"][i % 5],
                          status=statuses[i % len(statuses)], incident_date="2026-12-01",
                          description="Synthetic claim example for demonstration. Damage reported with supporting evidence.",
                          location="London", estimated_amount=round(rng.uniform(300, 6000), 2),
                          approved_amount=1200 if statuses[i % len(statuses)] in ("approved", "settlement", "closed") else 0,
                          assigned_to="claims@example.test", synthetic=True)
        db.add(cl); claims.append(cl)
    db.flush()
    for cl in claims:
        db.add(models.ClaimTimeline(claim_id=cl.id, event_type="created", description="Claim created (synthetic seed)", actor="system"))
    for i in range(6):
        db.add(models.UnderwritingApplication(customer_id=customers[i].id, product=products[i % 5],
               status=["submitted", "under_review", "approved", "referred"][i % 4],
               risk_factors={"synthetic": True, "age_band": "30-39", "claims_history": i % 3},
               quoted_premium=round(rng.uniform(300, 1200), 2), assigned_to="underwriter@example.test"))
    for i in range(4):
        db.add(models.FraudAlert(claim_id=claims[i].id, customer_id=claims[i].customer_id,
               signal=["high_value_relative_to_sum_insured", "no_supporting_documents", "pressure_language", "repeat_claims"][i],
               score=round(rng.uniform(0.4, 0.85), 2), status="open",
               explanation="This signal raises the probability that closer review is worthwhile. It is not evidence of wrongdoing."))
    for i in range(8):
        db.add(models.Document(owner_type="claim", owner_id=claims[i % len(claims)].id,
               customer_id=claims[i % len(claims)].customer_id, filename=f"evidence-{i}.txt",
               content_type="text/plain", size_bytes=120, classification=["photo_evidence", "police_report", "repair_estimate", "invoice"][i % 4],
               extracted_text="Synthetic evidence document. Photo of damage. Police report reference SYN-123. Repair estimate from garage.",
               scan_status="clean", uploaded_by="customer@example.test"))
    for i in range(6):
        db.add(models.Communication(customer_id=customers[i].id, channel="email", subject="Synthetic update",
               body="This is a synthetic communication for demonstration.", direction="outbound", status="sent"))
        db.add(models.Task(title=f"Synthetic task {i+1}", assignee="claims@example.test", status="open", priority="normal"))
        db.add(models.Payment(customer_id=customers[i].id, policy_id=policies[i].id, amount=round(rng.uniform(50, 900), 2),
               direction="inbound" if i % 2 else "outbound", status=["completed", "pending"][i % 2], reference=f"PAY-SYN-{i}"))
    for name, purpose, tier in [("Claims Triage Assistant", "Claim analysis recommendations", "high"),
                                ("Customer Service Assistant", "Policy question answering with citations", "medium"),
                                ("Document Classifier", "Classify uploaded evidence", "medium"),
                                ("Fraud Signal Detector", "Probabilistic risk signals", "high")]:
        db.add(models.AISystem(name=name, purpose=purpose, owner="governance@example.test", risk_tier=tier,
               data_used=["claims", "policy wording"], human_oversight="Human approval required for consequential actions"))
    db.flush()
    for name, template in PROMPT_TEMPLATES.items():
        db.add(models.Prompt(name=name, version=1, template=template, task=name, active=True))
    db.add(models.AIModel(name="local-deterministic-v1", provider="local", version="1", status="active",
           cost_per_1k_tokens=0, notes="Local deterministic provider, cost 0, no external calls"))
    for provider, model in [("openai", "gpt-4o-mini"), ("anthropic", "claude-sonnet"), ("azure", "azure-gpt-4o"), ("self_hosted", "self-hosted-llm")]:
        db.add(models.AIModel(name=model, provider=provider, version="stub", status="not_configured",
               notes="Stub behind env key, raises not-configured error"))
    for title, product, section, content in KNOWLEDGE:
        ingest_document(db, title, content, product=product, section=section)
    db.add(models.FeatureFlag(key="ai_claim_analysis", enabled=True, description="Enable AI claim analysis"))
    db.add(models.FeatureFlag(key="customer_ai_chat", enabled=True, description="Enable customer AI chat"))
    db.add(models.ConfigItem(key="approval_threshold_gbp", value={"amount": 500}, description="Payments at or above need human approval"))
    db.add(models.CatalogEntry(dataset="claims", description="Operational claims (synthetic seed)", owner="data@example.test",
           classification="confidential", columns=["id", "claim_number", "status", "estimated_amount"]))
    db.add(models.LineageEntry(source="operational_db.claims", target="warehouse.claims_by_status", transformation="Aggregate count by status"))
    db.add(models.DataQualityResult(dataset="claims", check_name="claim_number_not_null", passed=True, score=1.0, details="Synthetic seed check"))
    db.flush()
    refresh_warehouse(db)
    db.commit()
    return True
