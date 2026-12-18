import uuid
from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, ForeignKey, Integer, JSON, String, Text
from .db import Base


def uid():
    return str(uuid.uuid4())


def now():
    return datetime.now(timezone.utc)


class TS:
    created_at = Column(DateTime(timezone=True), default=now)
    updated_at = Column(DateTime(timezone=True), default=now, onupdate=now)


class User(Base, TS):
    __tablename__ = "users"
    id = Column(String, primary_key=True, default=uid)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    full_name = Column(String, default="")
    role = Column(String, default="Customer", index=True)
    customer_id = Column(String, ForeignKey("customers.id"), nullable=True)
    is_active = Column(Boolean, default=True)
    email_verified = Column(Boolean, default=False)
    verification_token = Column(String, nullable=True)
    reset_token = Column(String, nullable=True)
    reset_expires = Column(DateTime(timezone=True), nullable=True)
    mfa_secret = Column(String, nullable=True)
    mfa_enabled = Column(Boolean, default=False)
    failed_logins = Column(Integer, default=0)
    locked_until = Column(DateTime(timezone=True), nullable=True)


class Role(Base, TS):
    __tablename__ = "roles"
    id = Column(String, primary_key=True, default=uid)
    name = Column(String, unique=True)
    permissions = Column(JSON, default=list)
    description = Column(Text, default="")


class Session(Base, TS):
    __tablename__ = "sessions"
    id = Column(String, primary_key=True, default=uid)
    user_id = Column(String, ForeignKey("users.id"), index=True)
    refresh_hash = Column(String, index=True)
    family_id = Column(String, index=True)
    revoked = Column(Boolean, default=False)
    user_agent = Column(String, default="")
    ip = Column(String, default="")
    expires_at = Column(DateTime(timezone=True))


class Customer(Base, TS):
    __tablename__ = "customers"
    id = Column(String, primary_key=True, default=uid)
    full_name = Column(String)
    email = Column(String, index=True)
    phone = Column(String, default="")
    address = Column(Text, default="")
    date_of_birth = Column(String, default="")
    segment = Column(String, default="retail")
    synthetic = Column(Boolean, default=True)
    notes = Column(Text, default="")


class Policy(Base, TS):
    __tablename__ = "policies"
    id = Column(String, primary_key=True, default=uid)
    policy_number = Column(String, unique=True, index=True)
    customer_id = Column(String, ForeignKey("customers.id"), index=True)
    product = Column(String, index=True)  # motor home life health travel
    status = Column(String, default="active", index=True)
    premium = Column(Float, default=0)
    excess = Column(Float, default=0)
    sum_insured = Column(Float, default=0)
    start_date = Column(String, default="")
    end_date = Column(String, default="")
    cover_details = Column(JSON, default=dict)
    synthetic = Column(Boolean, default=True)


class ChangeRequest(Base, TS):
    __tablename__ = "policy_change_requests"
    id = Column(String, primary_key=True, default=uid)
    policy_id = Column(String, ForeignKey("policies.id"), index=True)
    requested_by = Column(String, default="")
    change_type = Column(String, default="")
    details = Column(Text, default="")
    status = Column(String, default="pending")


class Claim(Base, TS):
    __tablename__ = "claims"
    id = Column(String, primary_key=True, default=uid)
    claim_number = Column(String, unique=True, index=True)
    customer_id = Column(String, ForeignKey("customers.id"), index=True)
    policy_id = Column(String, ForeignKey("policies.id"), nullable=True, index=True)
    claim_type = Column(String, default="motor_accident")
    status = Column(String, default="draft", index=True)
    incident_date = Column(String, default="")
    description = Column(Text, default="")
    location = Column(String, default="")
    estimated_amount = Column(Float, default=0)
    approved_amount = Column(Float, default=0)
    reserve = Column(Float, default=0)
    assigned_to = Column(String, default="")
    department = Column(String, default="claims")
    decision = Column(String, default="")
    decision_reason = Column(Text, default="")
    risk_score = Column(Float, default=0)
    synthetic = Column(Boolean, default=True)


class ClaimTimeline(Base, TS):
    __tablename__ = "claim_timeline"
    id = Column(String, primary_key=True, default=uid)
    claim_id = Column(String, ForeignKey("claims.id"), index=True)
    event_type = Column(String)
    description = Column(Text, default="")
    actor = Column(String, default="system")


class ClaimMessage(Base, TS):
    __tablename__ = "claim_messages"
    id = Column(String, primary_key=True, default=uid)
    claim_id = Column(String, ForeignKey("claims.id"), index=True)
    sender_id = Column(String, default="")
    sender_role = Column(String, default="")
    body = Column(Text)


class Document(Base, TS):
    __tablename__ = "documents"
    id = Column(String, primary_key=True, default=uid)
    owner_type = Column(String, default="claim", index=True)
    owner_id = Column(String, default="", index=True)
    customer_id = Column(String, default="", index=True)
    filename = Column(String)
    content_type = Column(String, default="")
    size_bytes = Column(Integer, default=0)
    storage_path = Column(String, default="")
    classification = Column(String, default="unclassified")
    extracted_text = Column(Text, default="")
    scan_status = Column(String, default="clean")
    sha256 = Column(String, default="")
    uploaded_by = Column(String, default="")


class UnderwritingApplication(Base, TS):
    __tablename__ = "underwriting_applications"
    id = Column(String, primary_key=True, default=uid)
    customer_id = Column(String, default="", index=True)
    product = Column(String, default="motor")
    status = Column(String, default="submitted", index=True)
    risk_factors = Column(JSON, default=dict)
    quoted_premium = Column(Float, default=0)
    decision = Column(String, default="")
    decision_reason = Column(Text, default="")
    assigned_to = Column(String, default="")


class FraudAlert(Base, TS):
    __tablename__ = "fraud_alerts"
    id = Column(String, primary_key=True, default=uid)
    claim_id = Column(String, default="", index=True)
    customer_id = Column(String, default="")
    signal = Column(String)
    score = Column(Float, default=0)
    status = Column(String, default="open", index=True)
    explanation = Column(Text, default="")  # probabilistic language only


class FraudInvestigation(Base, TS):
    __tablename__ = "fraud_investigations"
    id = Column(String, primary_key=True, default=uid)
    alert_id = Column(String, ForeignKey("fraud_alerts.id"), index=True)
    investigator = Column(String, default="")
    status = Column(String, default="open")
    findings = Column(Text, default="")
    outcome = Column(String, default="")


class Communication(Base, TS):
    __tablename__ = "communications"
    id = Column(String, primary_key=True, default=uid)
    customer_id = Column(String, default="", index=True)
    channel = Column(String, default="in_app")
    subject = Column(String, default="")
    body = Column(Text, default="")
    direction = Column(String, default="outbound")
    status = Column(String, default="sent")
    sender_id = Column(String, default="")


class Task(Base, TS):
    __tablename__ = "tasks"
    id = Column(String, primary_key=True, default=uid)
    title = Column(String)
    description = Column(Text, default="")
    assignee = Column(String, default="", index=True)
    status = Column(String, default="open", index=True)
    priority = Column(String, default="normal")
    related_type = Column(String, default="")
    related_id = Column(String, default="")
    due_date = Column(String, default="")


class Notification(Base, TS):
    __tablename__ = "notifications"
    id = Column(String, primary_key=True, default=uid)
    user_id = Column(String, default="", index=True)
    customer_id = Column(String, default="", index=True)
    title = Column(String)
    body = Column(Text, default="")
    is_read = Column(Boolean, default=False)
    related_type = Column(String, default="")
    related_id = Column(String, default="")


class Payment(Base, TS):
    __tablename__ = "payments"
    id = Column(String, primary_key=True, default=uid)
    customer_id = Column(String, default="", index=True)
    policy_id = Column(String, default="")
    claim_id = Column(String, default="", index=True)
    amount = Column(Float, default=0)
    direction = Column(String, default="outbound")
    status = Column(String, default="pending", index=True)
    method = Column(String, default="bank_transfer")
    reference = Column(String, default="")


class AuditEvent(Base):
    __tablename__ = "audit_events"
    id = Column(String, primary_key=True, default=uid)
    seq = Column(Integer, unique=True, index=True)
    actor_id = Column(String, default="system")
    actor_role = Column(String, default="")
    action = Column(String, index=True)
    resource_type = Column(String, default="")
    resource_id = Column(String, default="")
    details = Column(JSON, default=dict)
    prev_hash = Column(String, default="")
    hash = Column(String, default="")
    created_at = Column(DateTime(timezone=True), default=now)


class OutboxEvent(Base, TS):
    __tablename__ = "outbox_events"
    id = Column(String, primary_key=True, default=uid)
    event_type = Column(String, index=True)
    payload = Column(JSON, default=dict)
    processed = Column(Boolean, default=False)


class KnowledgeDocument(Base, TS):
    __tablename__ = "knowledge_documents"
    id = Column(String, primary_key=True, default=uid)
    title = Column(String)
    source = Column(String, default="policy_wording")
    product = Column(String, default="", index=True)
    section = Column(String, default="")
    content = Column(Text)
    allowed_roles = Column(JSON, default=list)  # empty means all authenticated
    synthetic = Column(Boolean, default=True)


class KnowledgeChunk(Base, TS):
    __tablename__ = "knowledge_chunks"
    id = Column(String, primary_key=True, default=uid)
    document_id = Column(String, ForeignKey("knowledge_documents.id"), index=True)
    section = Column(String, default="")
    text = Column(Text)
    embedding = Column(JSON, default=list)  # pgvector in Postgres deployments, JSON locally


class AIRun(Base, TS):
    __tablename__ = "ai_runs"
    id = Column(String, primary_key=True, default=uid)
    trace_id = Column(String, index=True)
    agent = Column(String, default="")
    task = Column(String, default="")
    provider = Column(String, default="local")
    model = Column(String, default="local-deterministic-v1")
    actor_id = Column(String, default="")
    claim_id = Column(String, default="", index=True)
    input_summary = Column(Text, default="")
    output = Column(JSON, default=dict)
    citations = Column(JSON, default=list)
    tools_called = Column(JSON, default=list)
    retrieval = Column(JSON, default=list)
    context_trace = Column(JSON, default=dict)
    confidence = Column(Float, default=0)
    escalated = Column(Boolean, default=False)
    outcome = Column(String, default="")
    tokens_in = Column(Integer, default=0)
    tokens_out = Column(Integer, default=0)
    latency_ms = Column(Float, default=0)
    cost = Column(Float, default=0)
    prompt_name = Column(String, default="")
    prompt_version = Column(Integer, default=1)


class Approval(Base, TS):
    __tablename__ = "ai_approvals"
    id = Column(String, primary_key=True, default=uid)
    run_id = Column(String, default="", index=True)
    claim_id = Column(String, default="", index=True)
    action_type = Column(String)
    proposed_action = Column(JSON, default=dict)
    status = Column(String, default="pending", index=True)  # pending approved rejected modified info_requested escalated
    requested_by = Column(String, default="ai")
    decided_by = Column(String, default="")
    decision_note = Column(Text, default="")
    feedback = Column(Text, default="")


class Prompt(Base, TS):
    __tablename__ = "prompts"
    id = Column(String, primary_key=True, default=uid)
    name = Column(String, index=True)
    version = Column(Integer, default=1)
    template = Column(Text)
    task = Column(String, default="")
    active = Column(Boolean, default=True)


class AIModel(Base, TS):
    __tablename__ = "ai_models"
    id = Column(String, primary_key=True, default=uid)
    name = Column(String)
    provider = Column(String)
    version = Column(String, default="1")
    status = Column(String, default="active")
    cost_per_1k_tokens = Column(Float, default=0)
    notes = Column(Text, default="")


class AISystem(Base, TS):
    __tablename__ = "ai_systems"
    id = Column(String, primary_key=True, default=uid)
    name = Column(String)
    purpose = Column(Text, default="")
    owner = Column(String, default="")
    risk_tier = Column(String, default="medium")
    status = Column(String, default="active")
    data_used = Column(JSON, default=list)
    human_oversight = Column(Text, default="")


class RiskAssessment(Base, TS):
    __tablename__ = "risk_assessments"
    id = Column(String, primary_key=True, default=uid)
    ai_system_id = Column(String, default="", index=True)
    title = Column(String)
    likelihood = Column(Integer, default=3)
    impact = Column(Integer, default=3)
    mitigations = Column(Text, default="")
    status = Column(String, default="open")


class GovernanceIncident(Base, TS):
    __tablename__ = "governance_incidents"
    id = Column(String, primary_key=True, default=uid)
    title = Column(String)
    severity = Column(String, default="medium")
    status = Column(String, default="open")
    description = Column(Text, default="")
    ai_system_id = Column(String, default="")


class SecurityEvent(Base, TS):
    __tablename__ = "security_events"
    id = Column(String, primary_key=True, default=uid)
    event_type = Column(String, index=True)
    severity = Column(String, default="medium")
    actor_id = Column(String, default="")
    details = Column(JSON, default=dict)
    status = Column(String, default="open")


class ApiKey(Base, TS):
    __tablename__ = "api_keys"
    id = Column(String, primary_key=True, default=uid)
    name = Column(String)
    key_hash = Column(String)
    prefix = Column(String, default="")
    scopes = Column(JSON, default=list)
    revoked = Column(Boolean, default=False)
    created_by = Column(String, default="")


class FeatureFlag(Base, TS):
    __tablename__ = "feature_flags"
    id = Column(String, primary_key=True, default=uid)
    key = Column(String, unique=True)
    enabled = Column(Boolean, default=False)
    description = Column(Text, default="")


class ConfigItem(Base, TS):
    __tablename__ = "config_items"
    id = Column(String, primary_key=True, default=uid)
    key = Column(String, unique=True)
    value = Column(JSON, default=dict)
    description = Column(Text, default="")


class PipelineRun(Base, TS):
    __tablename__ = "pipeline_runs"
    id = Column(String, primary_key=True, default=uid)
    pipeline = Column(String, index=True)
    status = Column(String, default="success")
    rows_in = Column(Integer, default=0)
    rows_out = Column(Integer, default=0)
    details = Column(JSON, default=dict)


class DataQualityResult(Base, TS):
    __tablename__ = "data_quality_results"
    id = Column(String, primary_key=True, default=uid)
    dataset = Column(String, index=True)
    check_name = Column(String)
    passed = Column(Boolean, default=True)
    score = Column(Float, default=1)
    details = Column(Text, default="")


class LineageEntry(Base, TS):
    __tablename__ = "lineage_entries"
    id = Column(String, primary_key=True, default=uid)
    source = Column(String)
    target = Column(String)
    transformation = Column(Text, default="")


class CatalogEntry(Base, TS):
    __tablename__ = "catalog_entries"
    id = Column(String, primary_key=True, default=uid)
    dataset = Column(String, unique=True)
    description = Column(Text, default="")
    owner = Column(String, default="")
    classification = Column(String, default="internal")
    columns = Column(JSON, default=list)


class WarehouseMetric(Base, TS):
    __tablename__ = "warehouse_metrics"
    id = Column(String, primary_key=True, default=uid)
    metric = Column(String, index=True)
    dimension = Column(String, default="")
    value = Column(Float, default=0)


class EvaluationRun(Base, TS):
    __tablename__ = "evaluation_runs"
    id = Column(String, primary_key=True, default=uid)
    dataset = Column(String, default="golden_v1")
    metrics = Column(JSON, default=dict)
    passed_gate = Column(Boolean, default=False)
    details = Column(JSON, default=dict)
