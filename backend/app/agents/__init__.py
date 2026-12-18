"""Agents and secure tool layer. High-risk tools create human approval items instead of executing."""
from .. import models
from ..security import has_permission
from ..services import emit

TOOLS = [
    {"name": "get_claim", "description": "Read a claim by id", "required_role": "Claims Handler", "required_permission": "claim:read",
     "input_schema": {"claim_id": "string"}, "output_schema": {"claim": "object"}, "risk_level": "low", "audit_required": True, "approval_required": False},
    {"name": "search_knowledge", "description": "Search policy wording with citations", "required_role": "Customer", "required_permission": "ai:chat",
     "input_schema": {"query": "string"}, "output_schema": {"results": "array"}, "risk_level": "low", "audit_required": True, "approval_required": False},
    {"name": "classify_document", "description": "Classify an uploaded document", "required_role": "Claims Handler", "required_permission": "document:read",
     "input_schema": {"document_id": "string"}, "output_schema": {"classification": "string"}, "risk_level": "low", "audit_required": True, "approval_required": False},
    {"name": "request_evidence", "description": "Ask customer for missing evidence", "required_role": "Claims Handler", "required_permission": "message:send",
     "input_schema": {"claim_id": "string", "items": "array"}, "output_schema": {"sent": "boolean"}, "risk_level": "medium", "audit_required": True, "approval_required": False},
    {"name": "approve_claim_payment", "description": "Approve a claim payment", "required_role": "Claims Manager", "required_permission": "claim:approve_payment",
     "input_schema": {"claim_id": "string", "amount": "number"}, "output_schema": {"payment": "object"}, "risk_level": "high", "audit_required": True, "approval_required": True},
    {"name": "bind_policy", "description": "Bind a new policy", "required_role": "Underwriter", "required_permission": "underwriting:decide",
     "input_schema": {"application_id": "string"}, "output_schema": {"policy": "object"}, "risk_level": "high", "audit_required": True, "approval_required": True},
    {"name": "send_customer_message", "description": "Send a customer message (approval above threshold)", "required_role": "Customer Service", "required_permission": "message:send",
     "input_schema": {"customer_id": "string", "body": "string", "amount_mentioned": "number"}, "output_schema": {"sent": "boolean"}, "risk_level": "high", "audit_required": True, "approval_required": True},
    {"name": "flag_fraud_signal", "description": "Raise a probabilistic fraud risk signal", "required_role": "Fraud Investigator", "required_permission": "fraud:write",
     "input_schema": {"claim_id": "string", "signal": "string"}, "output_schema": {"alert": "object"}, "risk_level": "medium", "audit_required": True, "approval_required": False},
]
TOOL_MAP = {t["name"]: t for t in TOOLS}

AGENTS = [
    {"name": "supervisor", "description": "Routes tasks to specialist agents", "tools": ["search_knowledge"]},
    {"name": "claims_agent", "description": "Claim analysis and evidence checks", "tools": ["get_claim", "search_knowledge", "classify_document", "request_evidence", "approve_claim_payment"]},
    {"name": "policy_agent", "description": "Policy questions and changes", "tools": ["search_knowledge", "bind_policy"]},
    {"name": "underwriting_agent", "description": "Risk assessment support", "tools": ["search_knowledge", "bind_policy"]},
    {"name": "fraud_risk_agent", "description": "Probabilistic risk signals", "tools": ["get_claim", "flag_fraud_signal"]},
    {"name": "customer_service_agent", "description": "Customer answers with citations", "tools": ["search_knowledge", "send_customer_message"]},
    {"name": "document_agent", "description": "Document classification and extraction", "tools": ["classify_document"]},
    {"name": "research_agent", "description": "Knowledge research", "tools": ["search_knowledge"]},
    {"name": "reporting_agent", "description": "Operational reporting", "tools": ["search_knowledge"]},
]
AGENT_MAP = {a["name"]: a for a in AGENTS}

ROUTES = {"claim_analysis": "claims_agent", "policy_question": "policy_agent", "underwriting": "underwriting_agent",
          "fraud_review": "fraud_risk_agent", "customer_chat": "customer_service_agent",
          "document_classification": "document_agent", "research": "research_agent", "reporting": "reporting_agent"}


def route_task(task):
    return ROUTES.get(task, "supervisor")


def invoke_tool(db, user, agent_name, tool_name, args, claim_id=""):
    """Enforces agent allowlist, user permission, and human approval for high-risk tools."""
    agent = AGENT_MAP.get(agent_name)
    if not agent:
        return {"status": "denied", "reason": "unknown_agent"}
    if tool_name not in agent["tools"]:
        return {"status": "denied", "reason": "tool_not_in_agent_allowlist"}
    tool = TOOL_MAP.get(tool_name)
    if not tool:
        return {"status": "denied", "reason": "unknown_tool"}
    needs_approval = tool["approval_required"]
    if tool_name == "send_customer_message" and float(args.get("amount_mentioned", 0) or 0) <= 1000:
        needs_approval = False
    if needs_approval:
        approval = models.Approval(action_type=tool_name, claim_id=claim_id or args.get("claim_id", ""),
                                   proposed_action={"tool": tool_name, "args": args, "agent": agent_name},
                                   requested_by=f"agent:{agent_name}")
        db.add(approval); db.flush()
        emit(db, "ApprovalRequested", {"approval_id": approval.id, "claim_id": approval.claim_id})
        return {"status": "approval_required", "approval_id": approval.id,
                "message": "High-risk action held for human approval. AI recommends, a human decides."}
    if not has_permission(user, tool["required_permission"]):
        return {"status": "denied", "reason": f"missing_permission:{tool['required_permission']}"}
    return {"status": "executed", "tool": tool_name, "result": {"ok": True, "args": args}}
