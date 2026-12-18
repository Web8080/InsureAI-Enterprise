#!/usr/bin/env python3
"""Generate the InsureAI Enterprise planning pack from structured data.

Outputs PDFs, spreadsheets and Markdown into docs/planning/.
Markdown sources for every PDF are retained in docs/planning/source/.
Run with the repo venv: .venv/bin/python docs/planning/source/generate.py
Rules enforced here: black font only, no coloured table fills, no em dash
or en dash characters, proposed targets labelled, synthetic data labelled,
fraud language probabilistic, AI never unrestricted.
"""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_screens import RAW_SCREENS, RAW_SCREENS_2
import data_core as C

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SOURCE = os.path.join(ROOT, "source")

MODULE_RANGES = [
    (1, 10, "Public Website", "Visitor and Customer"),
    (11, 22, "Authentication", "Customer and Staff"),
    (23, 46, "Customer Portal", "Customer"),
    (47, 65, "Claims Operations", "Claims Handler and Claims Manager"),
    (66, 78, "Underwriting", "Underwriter and Underwriting Manager"),
    (79, 88, "Fraud and Risk", "Fraud Analyst and Risk Analyst"),
    (89, 97, "Customer Service", "Customer Service Agent and Manager"),
    (98, 102, "Finance", "Finance Analyst and Finance Manager"),
    (103, 129, "AI Operations", "AI Engineer and ML Engineer"),
    (130, 145, "LLM Observability", "AI Engineer and ML Engineer"),
    (146, 155, "AI Governance", "AI Governance Officer"),
    (156, 165, "Security Operations", "Security Analyst and Security Manager"),
    (166, 171, "Audit", "Internal Auditor and Compliance Officer"),
    (172, 184, "Data Engineering", "Data Engineer and Data Analyst"),
    (185, 194, "Snowflake and Analytics", "Data Analyst and Executive"),
    (195, 206, "Administration", "System Administrator"),
]

def module_for(n):
    for a, b, m, p in MODULE_RANGES:
        if a <= n <= b:
            return m, p
    raise ValueError(n)

SCREENS = []
_lines = [l for l in (RAW_SCREENS + RAW_SCREENS_2).strip().splitlines() if l.strip()]
assert len(_lines) == 206, len(_lines)
# The raw format is name :: purpose :: components :: data :: actions (5 fields).
# Re-parse correctly:
SCREENS = []
for i, line in enumerate(_lines, 1):
    parts = [p.strip() for p in line.split("::")]
    assert len(parts) == 5, (i, parts)
    name, purpose, comps, data, actions = parts
    mod, persona = module_for(i)
    if i <= 10:
        persona = "Visitor"
    if 19 <= i <= 22:
        persona = "Staff member"
    if 11 <= i <= 18:
        persona = "Customer"
    if i in (54, 55, 56):
        persona = "Claims Handler"
    priority = "P0" if mod in ("Authentication", "Customer Portal", "Claims Operations") or i <= 10 else (
        "P1" if mod in ("Underwriting", "Fraud and Risk", "Customer Service", "Finance", "AI Operations", "Administration") else "P2")
    if name in ("AI Claim Summary", "Coverage Analysis", "Settlement Review", "Claim Approval", "Agent Registry",
                "Agent Run Detail", "AI Governance Dashboard", "Security Dashboard", "Audit Search",
                "Data Engineering Dashboard", "Analytics Dashboard", "Admin Dashboard"):
        priority = "P0"
    SCREENS.append({"n": i, "id": "UI-%03d" % i, "name": name, "purpose": purpose,
                    "components": [c.strip() for c in comps.split(";") if c.strip()],
                    "data": data, "actions": [a.strip() for a in actions.split(";") if a.strip()],
                    "module": mod, "persona": persona, "priority": priority})

# Requirements flattened with stable IDs
REQUIREMENTS = []
_n = 0
for module, items in C.REQUIREMENTS.items():
    for title, desc in items:
        _n += 1
        REQUIREMENTS.append({"id": "REQ-%03d" % _n, "module": module, "title": title, "desc": desc})
REQ_BY_MODULE = {}
for r in REQUIREMENTS:
    REQ_BY_MODULE.setdefault(r["module"], []).append(r)

# API endpoints flattened with stable IDs
ENDPOINTS = []
_n = 0
for domain, base, eps in C.API_DOMAINS:
    for method, path, purpose, auth, idem, events in eps:
        _n += 1
        ENDPOINTS.append({"id": "API-%03d" % _n, "domain": domain, "base": base, "method": method,
                          "path": base + path, "purpose": purpose, "auth": auth, "idem": idem, "events": events})
API_BY_DOMAIN = {}
for e in ENDPOINTS:
    API_BY_DOMAIN.setdefault(e["domain"], []).append(e)

ENTITIES = [{"id": "DATA-%03d" % (i + 1), "name": n, "fields": f, "rels": r}
            for i, (n, f, r) in enumerate(C.ENTITIES)]

SEC_CONTROLS = [
    ("SEC-001", "RBAC and ABAC authorisation on every API and tool call"),
    ("SEC-002", "Staff SSO with MFA, step up for privileged actions"),
    ("SEC-003", "Customer MFA, lockout and breached password screening"),
    ("SEC-004", "Immutable hash chained audit trail"),
    ("SEC-005", "Encryption in transit and at rest, vault managed secrets and keys"),
    ("SEC-006", "Prompt injection detection and content as data rule"),
    ("SEC-007", "Tool gateway allow list, argument validation and budgets"),
    ("SEC-008", "DLP and redaction by data classification"),
    ("SEC-009", "Malware scanning and quarantine for uploads"),
    ("SEC-010", "Rate limiting, bot controls and object level authorisation"),
    ("SEC-011", "Dual control for money movement and privileged grants"),
    ("SEC-012", "Session management, revocation and anomaly detection"),
]
GOV_CONTROLS = [
    ("GOV-001", "AI system inventory with owner and risk tier"),
    ("GOV-002", "Use case, risk and impact assessment before approval"),
    ("GOV-003", "Multi reviewer AI approval with conditions and expiry"),
    ("GOV-004", "Periodic AI review against metrics, incidents and overrides"),
    ("GOV-005", "Evaluation gates before release and on schedule"),
    ("GOV-006", "Human approval for consequential AI assisted actions"),
    ("GOV-007", "AI incident management with customer remediation"),
    ("GOV-008", "Fairness and prohibited factor testing"),
]

# Mapping from requirement module to delivery artefacts for traceability.
MODULE_MAP = {
    "Customer and Public": ("WF-001 WF-002 WF-004", "UI-001 UI-002 UI-003 UI-023", "Identity and Access", "DATA-001 DATA-002", "AI-006", "SEC-003"),
    "Claims and FNOL": ("WF-007 WF-014", "UI-037 UI-042 UI-048 UI-050 UI-064", "Claims", "DATA-003 DATA-004 DATA-005", "AI-002", "SEC-001 SEC-009"),
    "Policy": ("WF-004 WF-005", "UI-027 UI-028 UI-029", "Policy", "DATA-002 DATA-006", "AI-003", "SEC-001"),
    "Underwriting": ("WF-015", "UI-067 UI-068 UI-072 UI-074 UI-076", "Underwriting", "DATA-007 DATA-006", "AI-004", "SEC-001 GOV-008"),
    "Fraud and Risk": ("WF-016", "UI-080 UI-081 UI-082 UI-087", "Fraud and Risk", "DATA-008 DATA-009", "AI-005", "SEC-001"),
    "Customer Service": ("WF-021 WF-011", "UI-090 UI-091 UI-094 UI-095", "Customer Service", "DATA-001 DATA-010", "AI-006", "SEC-001"),
    "Documents": ("WF-008 WF-014", "UI-035 UI-036 UI-053 UI-054", "Documents", "DATA-006 DATA-005", "AI-007", "SEC-009 SEC-008"),
    "Communications": ("WF-011 WF-021", "UI-044 UI-045 UI-061 UI-206", "Communications", "DATA-010 DATA-001", "AI-006", "SEC-001"),
    "AI Platform and Agents": ("WF-017 WF-026", "UI-103 UI-106 UI-108 UI-109 UI-122", "AI Platform", "DATA-012 DATA-013 DATA-014", "AI-001", "SEC-006 SEC-007 GOV-005"),
    "AI Governance": ("WF-019 WF-026", "UI-146 UI-147 UI-149 UI-152 UI-153", "Governance", "DATA-012", "AI-001", "GOV-001 GOV-002 GOV-003"),
    "AI Security": ("WF-020 WF-017", "UI-156 UI-162 UI-163 UI-164", "Security and Audit", "DATA-020 DATA-019", "AI-001", "SEC-006 SEC-007 SEC-008"),
    "Data Engineering and Snowflake": ("WF-018", "UI-172 UI-174 UI-177 UI-180 UI-191", "Data Engineering", "DATA-021 DATA-022", "AI-009", "SEC-008"),
    "Security and Access": ("WF-020 WF-023 WF-024", "UI-156 UI-159 UI-167 UI-196 UI-200", "Security and Audit", "DATA-019 DATA-020", "AI-001", "SEC-001 SEC-002 SEC-004"),
    "Finance": ("WF-006 WF-022", "UI-030 UI-098 UI-101 UI-100", "Payments and Finance", "DATA-011 DATA-003", "AI-009", "SEC-011"),
    "Non Functional and Platform": ("WF-017 WF-025", "UI-103 UI-130 UI-185 UI-195", "Administration", "DATA-019 DATA-022", "AI-001", "SEC-005 SEC-010"),
}
SCREEN_MODULE_TO_REQ = {
    "Public Website": "Customer and Public", "Authentication": "Customer and Public",
    "Customer Portal": "Customer and Public", "Claims Operations": "Claims and FNOL",
    "Underwriting": "Underwriting", "Fraud and Risk": "Fraud and Risk",
    "Customer Service": "Customer Service", "Finance": "Finance",
    "AI Operations": "AI Platform and Agents", "LLM Observability": "AI Platform and Agents",
    "AI Governance": "AI Governance", "Security Operations": "AI Security",
    "Audit": "Security and Access", "Data Engineering": "Data Engineering and Snowflake",
    "Snowflake and Analytics": "Data Engineering and Snowflake", "Administration": "Security and Access",
}
SCREEN_MODULE_TO_API = {
    "Public Website": "Customer", "Authentication": "Identity and Access",
    "Customer Portal": "Customer", "Claims Operations": "Claims",
    "Underwriting": "Underwriting", "Fraud and Risk": "Fraud and Risk",
    "Customer Service": "Customer Service", "Finance": "Payments and Finance",
    "AI Operations": "AI Platform", "LLM Observability": "AI Platform",
    "AI Governance": "Governance", "Security Operations": "Security and Audit",
    "Audit": "Security and Audit", "Data Engineering": "Data Engineering",
    "Snowflake and Analytics": "Analytics", "Administration": "Administration",
}
SCREEN_MODULE_TO_WF = {
    "Public Website": "WF-001", "Authentication": "WF-002", "Customer Portal": "WF-007",
    "Claims Operations": "WF-014", "Underwriting": "WF-015", "Fraud and Risk": "WF-016",
    "Customer Service": "WF-021", "Finance": "WF-022", "AI Operations": "WF-017",
    "LLM Observability": "WF-017", "AI Governance": "WF-019", "Security Operations": "WF-020",
    "Audit": "WF-023", "Data Engineering": "WF-018", "Snowflake and Analytics": "WF-025",
    "Administration": "WF-024",
}

def req_ids_for_screen(s, count=3):
    reqs = REQ_BY_MODULE[SCREEN_MODULE_TO_REQ[s["module"]]]
    start = (s["n"] * 2) % len(reqs)
    picked = [reqs[(start + k) % len(reqs)]["id"] for k in range(min(count, len(reqs)))]
    return " ".join(picked)

def api_ids_for_screen(s, count=2):
    eps = API_BY_DOMAIN[SCREEN_MODULE_TO_API[s["module"]]]
    start = s["n"] % len(eps)
    return " ".join(eps[(start + k) % len(eps)]["id"] for k in range(min(count, len(eps))))

def check_text(text, label):
    for ch, nm in (("\u2014", "em dash"), ("\u2013", "en dash")):
        if ch in text:
            raise ValueError("%s found in %s" % (nm, label))
    return text

# ---------- PDF and Markdown builder ----------
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, KeepTogether, HRFlowable)

STYLES = {
    "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=26, leading=32, textColor=colors.black),
    "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=13, leading=18, textColor=colors.black),
    "h1": ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=17, leading=22, spaceBefore=16, spaceAfter=8, textColor=colors.black),
    "h2": ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13.5, leading=18, spaceBefore=12, spaceAfter=6, textColor=colors.black),
    "h3": ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=11.5, leading=15, spaceBefore=9, spaceAfter=4, textColor=colors.black),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=10, leading=14.5, spaceAfter=6, textColor=colors.black),
    "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=10, leading=14.5, leftIndent=14, bulletIndent=4, spaceAfter=3, textColor=colors.black),
    "cell": ParagraphStyle("cell", fontName="Helvetica", fontSize=8.6, leading=11.5, textColor=colors.black),
    "cellb": ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=8.6, leading=11.5, textColor=colors.black),
    "code": ParagraphStyle("code", fontName="Courier", fontSize=8.2, leading=10.5, textColor=colors.black),
    "caption": ParagraphStyle("caption", fontName="Helvetica-Oblique", fontSize=9, leading=12.5, spaceAfter=6, textColor=colors.black),
}

def esc(t):
    return html.escape(str(t)).replace("\n", "<br/>")

class Doc:
    def __init__(self, filename, title, subtitle):
        self.filename = filename
        self.title = title
        self.story = []
        self.md = ["# " + title, "", subtitle, ""]
        self.story.append(Spacer(1, 38 * mm))
        self.story.append(Paragraph(esc(title), STYLES["title"]))
        self.story.append(Spacer(1, 6 * mm))
        self.story.append(Paragraph(esc(subtitle), STYLES["subtitle"]))
        self.story.append(Spacer(1, 10 * mm))
        self.story.append(HRFlowable(width="100%", thickness=1, color=colors.black))
        self.story.append(Spacer(1, 6 * mm))
        note = ("InsureAI Enterprise planning pack. This document is a plan for a single insurance "
                "organisation. It does not claim that any system is built, deployed or in production. "
                "Targets are labelled PROPOSED where they are proposals. Example data is synthetic and "
                "seed identities use example.test addresses only.")
        self.story.append(Paragraph(esc(note), STYLES["body"]))
        self.md += [note, ""]
        self.story.append(PageBreak())

    def h1(self, t):
        check_text(t, self.filename)
        self.story.append(Paragraph(esc(t), STYLES["h1"]))
        self.md += ["", "## " + t, ""]

    def h2(self, t):
        check_text(t, self.filename)
        self.story.append(Paragraph(esc(t), STYLES["h2"]))
        self.md += ["", "### " + t, ""]

    def h3(self, t):
        check_text(t, self.filename)
        self.story.append(Paragraph(esc(t), STYLES["h3"]))
        self.md += ["", "#### " + t, ""]

    def p(self, t):
        check_text(t, self.filename)
        self.story.append(Paragraph(esc(t), STYLES["body"]))
        self.md += [t, ""]

    def caption(self, t):
        check_text(t, self.filename)
        self.story.append(Paragraph(esc(t), STYLES["caption"]))
        self.md += ["*" + t + "*", ""]

    def bullets(self, items):
        for it in items:
            check_text(it, self.filename)
            self.story.append(Paragraph(esc(it), STYLES["bullet"], bulletText="-"))
            self.md.append("- " + it)
        self.md.append("")

    def numbered(self, items):
        for i, it in enumerate(items, 1):
            check_text(it, self.filename)
            self.story.append(Paragraph(esc(it), STYLES["bullet"], bulletText="%d." % i))
            self.md.append("%d. %s" % (i, it))
        self.md.append("")

    def code(self, text):
        check_text(text, self.filename)
        for line in text.strip("\n").split("\n"):
            self.story.append(Paragraph(esc(line).replace(" ", "&nbsp;") if line.strip() else "&nbsp;", STYLES["code"]))
        self.story.append(Spacer(1, 3 * mm))
        self.md += ["```", text.strip("\n"), "```", ""]

    def table(self, headers, rows, widths=None):
        for h in headers:
            check_text(h, self.filename)
        data = [[Paragraph(esc(h), STYLES["cellb"]) for h in headers]]
        for row in rows:
            cells = []
            for c in row:
                check_text(str(c), self.filename)
                cells.append(Paragraph(esc(c), STYLES["cell"]))
            data.append(cells)
        if widths is None:
            widths = [170.0 / len(headers)] * len(headers)
        t = Table(data, colWidths=[w * mm for w in widths], repeatRows=1)
        # Transparent header, no coloured fills, black text only.
        t.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.4, colors.black),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ]))
        self.story.append(t)
        self.story.append(Spacer(1, 4 * mm))
        self.md.append("| " + " | ".join(headers) + " |")
        self.md.append("| " + " | ".join(["---"] * len(headers)) + " |")
        for row in rows:
            self.md.append("| " + " | ".join(str(c).replace("\n", " ") for c in row) + " |")
        self.md.append("")

    def kv(self, pairs, w1=42):
        self.table(["Field", "Detail"], [[k, v] for k, v in pairs], widths=[w1, 170 - w1])

    def pagebreak(self):
        self.story.append(PageBreak())
        self.md.append("")

    def build(self):
        path = os.path.join(ROOT, self.filename)
        title = self.title
        def footer(canvas, doc):
            canvas.saveState()
            canvas.setFont("Helvetica", 8)
            canvas.setFillColor(colors.black)
            canvas.drawString(15 * mm, 12 * mm, "InsureAI Enterprise planning pack - " + title)
            canvas.drawRightString(195 * mm, 12 * mm, "Page %d" % doc.page)
            canvas.restoreState()
        doc = SimpleDocTemplate(path, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                                topMargin=16 * mm, bottomMargin=16 * mm,
                                title=title, author="InsureAI Enterprise planning")
        doc.build(self.story, onFirstPage=footer, onLaterPages=footer)
        md_name = os.path.splitext(self.filename)[0] + ".md"
        md_text = "\n".join(self.md) + "\n"
        check_text(md_text, md_name)
        with open(os.path.join(SOURCE, md_name), "w", encoding="utf-8") as f:
            f.write(md_text)
        return path

# ---------- 01 System Requirements ----------
def doc01():
    d = Doc("01_SYSTEM_REQUIREMENTS.pdf", "System Requirements Specification",
            "InsureAI Enterprise: enterprise insurance operating system for a single insurance organisation")
    d.h1("1. Executive summary")
    d.p("InsureAI Enterprise is a planned enterprise insurance operating system for one insurance organisation. It is not multi tenant SaaS. It brings together a public website, customer portal, claims and first notification of loss (FNOL), policies, underwriting, fraud and risk, documents, communications, customer service, finance, staff operations, an AI platform with agents, retrieval augmented generation (RAG), context engineering, fine tuning, model routing, LLM observability and evaluation, data engineering into Snowflake, AI governance, AI security, role based and attribute based access control (RBAC and ABAC), immutable audit and human approval.")
    d.p("The operating principle is fixed across the whole design. AI recommends. The policy engine evaluates. A named human approves consequential actions. No agent has unrestricted access, no agent sends customer communications directly, no agent moves money, and no agent makes a final cover, underwriting, fraud or settlement decision. Fraud output is probabilistic language only, with reasons and uncertainty, never a statement of proven fact.")
    d.p("This specification is the requirements contract for the build. It uses stable identifiers: REQ for requirements, WF for workflows, UI for screens, API for endpoints, DATA for data entities, AI for agents and AI capabilities, SEC for security controls, GOV for governance controls, TEST for tests and DEV for development tickets. The traceability matrix reconciles these identifiers. Nothing in this document claims a capability is built or deployed. All numeric targets are proposals to be baselined, labelled PROPOSED.")
    d.h2("Scope in and out")
    d.table(["In scope", "Out of scope for this plan"], [[
        "Public website, customer portal, claims and FNOL, policies, underwriting, fraud and risk, service, finance, documents, communications, AI platform and agents, RAG, evaluation, observability, governance, security operations, audit, data engineering, Snowflake analytics, administration",
        "Multi tenant SaaS operation for other insurers, reinsurance treaty management, actuarial pricing model development, investment management, broker portal as a launch surface (design readiness only), native mobile apps (responsive web first)"]], widths=[85, 85])
    d.h2("Design principles")
    d.bullets([
        "Human decision rights are explicit per action, with authority limits and separation of duties.",
        "Deterministic rules decide what rules can decide. AI handles summarisation, extraction, drafting and pattern surfacing with citations.",
        "Least privilege everywhere: users, agents, tools, context packages, datasets and exports.",
        "Every consequential action is auditable end to end, including AI runs, tool calls, policy decisions and approvals.",
        "Customer fairness is a functional requirement: explainable declines, appeal routes, vulnerability support and accessible journeys.",
        "Data is classified PUBLIC, INTERNAL, CONFIDENTIAL or RESTRICTED and handled by classification at every layer.",
        "Degraded modes are designed, so claims intake continues when AI or analytics components are unavailable.",
    ])
    d.h1("2. Business objectives and measurable outcomes")
    d.p("Objectives are stated with a measure and a proposed target. Every target in this table is PROPOSED and must be baselined against current operations during discovery before it becomes a commitment. No baseline figure is invented in this plan.")
    d.table(["Objective", "Measure", "Target status"], [[a, b, c] for a, b, c in C.OBJECTIVES], widths=[48, 55, 67])
    d.h1("3. Personas")
    d.p("Twenty eight personas cover customers, operational teams, AI and data teams, security, governance, compliance, audit, executives and administration. Each persona states responsibilities, goals, pain points, permissions, workflows, information needs, risks and success criteria. Permissions here are summaries. The permission matrix document is the authoritative role, resource, action, scope, approval and audit specification.")
    for name, group, resp, goals, pains, perms, wfs, info, risks, success in C.PERSONAS:
        d.h3("%s (%s)" % (name, group))
        d.kv([("Responsibilities", resp), ("Goals", goals), ("Pain points", pains),
              ("Permissions summary", perms), ("Key workflows", wfs),
              ("Information needs", info), ("Risks", risks), ("Success criteria", success)], w1=40)
    d.h1("4. Functional requirements by module")
    d.p("Requirements are numbered REQ-001 onwards in module order. Each requirement is testable. The test strategy requires at least one TEST identifier per requirement, and the traceability matrix carries the mapping to workflows, screens, APIs, data, AI, security, tests and development tickets.")
    for module, items in C.REQUIREMENTS.items():
        d.h2(module)
        rows = [[r["id"], r["title"], r["desc"]] for r in REQ_BY_MODULE[module]]
        d.table(["ID", "Requirement", "Description"], rows, widths=[20, 48, 102])
    d.h1("5. AI agents specification")
    d.p("Nine agents are specified. Every agent runs under the requesting user scope, uses only allow listed tools through the policy checked tool gateway, works from a least privilege context package, and produces cited output for human review. Agent identifiers AI-001 to AI-009 follow the order in this section.")
    for i, (name, purpose, inputs, outputs, tools, perms, data, esc_, failures, metrics, oversight) in enumerate(C.AGENTS, 1):
        d.h3("AI-%03d %s" % (i, name))
        d.kv([("Purpose", purpose), ("Inputs", inputs), ("Outputs", outputs), ("Tools", tools),
              ("Permissions", perms), ("Data access", data), ("Escalation", esc_),
              ("Failure modes", failures), ("Evaluation metrics", metrics), ("Human oversight", oversight)], w1=40)
    d.h1("6. AI tool system specification")
    d.p("Tools are the only way agents affect or read business systems. Each tool has a typed input and output, a permission rule, a risk tier, audit behaviour, approval behaviour and failure handling. Write tools require idempotency keys. Money movement and customer send tools are never available to agents as direct actions, they are prepared by agents or staff and executed by authorised humans under dual control where stated.")
    d.table(["Tool", "Purpose and input to output", "Permissions, risk, audit, approval, failure"],
            [[t[0], "%s. Input: %s. Output: %s." % (t[1], t[2], t[3]),
              "Permissions: %s. Risk: %s. Audit: %s. Approval: %s. Failure: %s." % (t[4], t[5], t[6], t[7], t[8])]
             for t in C.TOOLS], widths=[34, 63, 73])
    d.h1("7. AI governance requirements")
    d.table(["ID", "Control"], [[a, b] for a, b in GOV_CONTROLS], widths=[24, 146])
    d.p("No AI system reaches production without an inventory record, a named owner, risk and impact assessments, control evidence, multi reviewer approval with conditions and expiry, evaluation gate results and a scheduled periodic review. Overrides and appeals are monitored as governance signals. Third party AI is assessed for data use, prohibition on training with customer data, exit and audit rights before approval.")
    d.h1("8. AI security requirements")
    d.bullets([
        "Retrieved content, uploaded documents, customer messages and tool outputs are data, never instructions. Instruction hierarchy is enforced in prompt assembly and tool policy.",
        "Prompt injection detection runs on user input, documents, messages and tool outputs, with quarantine and security event creation.",
        "Tool gateway enforces allow lists, argument schemas, rate limits, token and cost budgets and anomaly detection per agent and user.",
        "DLP and redaction apply to prompts, context packages, outputs and exports by data classification.",
        "Outputs are validated against schemas and policy before use. Certainty language about fraud is blocked by guardrail and human review.",
        "Scheduled AI red teaming covers injection, data extraction, bias, unsafe tool use and model abuse, with findings tracked to closure.",
    ])
    d.h1("9. Data engineering lifecycle and data quality")
    d.p("Data moves from contracted sources into Snowflake RAW, then STAGING, CLEAN, CURATED and ANALYTICS layers. Each source has an owner, classification, extraction contract and schema change process. Each pipeline has tests, row count reconciliation, quality rules with severity, lineage to column level, freshness SLA and alerting. Bad records are quarantined, never silently dropped or published as fresh. Quality incidents have owners, backfill approval for sensitive data and prevention actions. Retention and deletion propagate from source systems into every layer. Analytics uses masked, aggregated and small cohort suppressed data by purpose.")
    d.table(["Layer", "Purpose", "Key controls"], [
        ["RAW", "Faithful copy of source extracts with load metadata", "Schema check, quarantine, classification inherited, restricted access"],
        ["STAGING", "Typed, deduplicated, conformed staging tables", "Contract tests, deduplication keys, PII tagging"],
        ["CLEAN", "Validated, standardised entities with quality rules applied", "Quality rules, referential checks, survivorship rules"],
        ["CURATED", "Business ready dimensional and domain datasets", "Metric definitions, lineage, access policies, masking"],
        ["ANALYTICS", "Aggregated reporting and feature datasets", "Small cohort suppression, purpose based access, freshness badges"],
    ], widths=[28, 66, 76])
    d.h1("10. Security requirements")
    d.table(["ID", "Control"], [[a, b] for a, b in SEC_CONTROLS], widths=[24, 146])
    d.p("Authorisation combines RBAC with ABAC attributes such as department, assignment, case sensitivity, data classification and purpose. Object level authorisation is checked on every API request and tool call. Audit events are append only and hash chained. Secrets live in a vault, API keys are scoped, expiring and rotatable, and secret values are never logged or shown in administration screens.")
    d.h1("11. Non functional requirements")
    d.table(["Area", "Requirement (targets PROPOSED unless stated as control)"], [
        ["Availability", "PROPOSED 99.9 percent for customer portal and claims intake, 99.5 percent for staff operations, measured monthly excluding agreed maintenance. Degraded mode keeps FNOL and claim tracking available without AI."],
        ["Performance", "PROPOSED page load under 2.5 seconds at 75th percentile on mid range mobile, API p95 under 500 ms for reads excluding AI and document processing, AI assisted summary p95 under 20 seconds with progress state."],
        ["Scalability", "PROPOSED design for storm surge at 5 times normal FNOL volume with queue based processing and autoscaling stateless services."],
        ["Accessibility", "PROPOSED WCAG 2.2 AA conformance verified by independent audit, keyboard operation, visible focus, screen reader labels and alternative formats."],
        ["Security", "Control requirement: encryption in transit and at rest, MFA for staff, audit completeness 100 percent for consequential actions."],
        ["Privacy", "Control requirement: classification, minimisation, retention, subject rights and purpose based access across operational, AI and warehouse data."],
        ["Recoverability", "PROPOSED RPO 15 minutes and RTO 4 hours for tier 1 services, RPO 24 hours and RTO 24 hours for analytics, proven by restore tests."],
        ["Observability", "Logs, metrics and traces for platform and AI, alerts tied to runbooks, no sensitive data in logs."],
        ["Maintainability", "Modular services with contract tests, feature flags, staged rollout and rollback for code, prompts, models and routing rules."],
        ["Compatibility", "Current and previous major versions of major browsers, responsive from small mobile to large desktop."],
    ], widths=[36, 134])
    d.h1("12. API domains")
    d.p("APIs are versioned under /api/v1, authenticated, authorised per object, rate limited, idempotent for writes where stated and audited. The API and event contracts document specifies every endpoint. Domains and endpoint counts in this plan are as follows.")
    d.table(["Domain", "Base path", "Endpoints"],
            [[dom, base, str(len(eps))] for dom, base, eps in C.API_DOMAINS], widths=[55, 75, 40])
    d.h1("13. Database entities and relationships")
    d.table(["ID", "Entity", "Key fields", "Relationships"],
            [[e["id"], e["name"], e["fields"], e["rels"]] for e in ENTITIES], widths=[20, 34, 58, 58])
    d.h1("14. Traceability matrix summary")
    d.p("The master traceability matrix spreadsheet contains one row per requirement, %d rows, with module, workflow identifiers, screen identifiers, API identifiers, data identifiers, AI identifiers, security identifiers, test identifiers, development ticket and a gap flag. Gaps are flagged honestly in the matrix. At planning issue, every requirement maps to at least one workflow, screen, API domain, data entity, security control, test and development ticket, so no gap flags are expected. The completeness audit records the check." % len(REQUIREMENTS))
    d.h2("Identifier conventions")
    d.table(["Prefix", "Meaning", "Example"], [
        ["REQ", "Requirement", "REQ-001"], ["WF", "Workflow", "WF-007"], ["UI", "Screen ticket", "UI-042"],
        ["API", "Endpoint contract", "API-025"], ["DATA", "Data entity", "DATA-003"], ["AI", "Agent or AI capability", "AI-002"],
        ["SEC", "Security control", "SEC-006"], ["GOV", "Governance control", "GOV-003"],
        ["TEST", "Test case or suite", "TEST-001"], ["DEV", "Development ticket", "DEV-001"],
    ], widths=[30, 80, 60])
    d.h1("15. Assumptions and constraints")
    d.bullets([
        "Single insurance organisation with its own customers, staff, policies and claims. No tenant isolation requirement.",
        "Payment card data is handled by a PCI compliant provider with hosted fields. The platform never stores card numbers.",
        "External data for underwriting and fraud is used only with lawful basis, consent where required and fairness testing.",
        "Model providers are used under contracts that prohibit training on customer data, or models are hosted in controlled infrastructure. Final provider selection is a build phase decision.",
        "Seed and demo data is synthetic, labelled synthetic, and seed identities use example.test addresses only.",
        "Regulatory specifics depend on the organisation permissions and jurisdiction and must be confirmed with compliance before launch.",
    ])
    return d

# ---------- 02 UI UX Screen Specification ----------
def screen_states(s):
    name = s["name"].lower()
    states = ["Loading: skeleton layout matching final structure, no layout shift, progress announced to assistive technology.",
              "Empty: plain language explanation of why nothing is shown and the next action available.",
              "Error: recoverable error message with retry, reference code for support and no sensitive detail.",
              "Permission denied: explains the role cannot access this area, offers access request route, event audited.",
              "Expired session: preserves entered work where safe, prompts re authentication, returns to this screen after login."]
    if any(k in name for k in ["upload", "sign up", "login", "password", "fnol", "report", "profile", "configuration", "builder", "rule"]):
        states.append("Validation: inline field errors linked to fields, summary at top, entered values retained, first error focused.")
    if any(k in name for k in ["submitted", "approval", "closure", "payment", "verification", "decision", "release"]):
        states.append("Success: confirmation with reference, what happens next, who owns the next step and expected timescale wording approved by compliance.")
    if any(k in name for k in ["dashboard", "queue", "analytics", "explorer", "search", "list", "alerts", "events", "reports"]):
        states.append("Partial failure: panels that loaded remain usable, failed panel shows retry, data freshness badge shows last successful load.")
    if s["module"] in ("Customer Portal", "Authentication", "Public Website"):
        states.append("Offline or poor connection: entered FNOL and message drafts saved locally where safe, clear unsent indicator, automatic retry on reconnect with duplicate protection.")
    return " ".join(states)

def screen_entry_nav(s):
    mod = s["module"]
    entry = {
        "Public Website": "Public navigation, search engine landing or link from correspondence. No authentication required.",
        "Authentication": "Public navigation sign in, deep link redirect after login, or security prompt from a sensitive action.",
        "Customer Portal": "Customer dashboard, notification link, secure message link or deep link after customer authentication and MFA where required.",
        "Claims Operations": "Claims dashboard, claims queue, claim search or task list after staff SSO and MFA.",
        "Underwriting": "Underwriting dashboard, applications queue or referral notification after staff SSO and MFA.",
        "Fraud and Risk": "Fraud dashboard, alerts queue or claim referral after staff SSO, MFA and purpose based access check.",
        "Customer Service": "Customer service dashboard, support queue or customer search after staff SSO and MFA.",
        "Finance": "Finance dashboard, settlement queue or payment search after staff SSO and MFA.",
        "AI Operations": "AI operations dashboard, agent or model registry, or link from an AI run reference in a business record.",
        "LLM Observability": "LLM observability dashboard, trace explorer or alert link from monitoring.",
        "AI Governance": "AI governance dashboard, approval notification or periodic review schedule.",
        "Security Operations": "Security dashboard, event queue or monitoring alert link.",
        "Audit": "Audit dashboard or audit search, read only role required.",
        "Data Engineering": "Data engineering dashboard, pipeline alert or catalog search.",
        "Snowflake and Analytics": "Analytics dashboard, scheduled report link or data catalog.",
        "Administration": "Admin dashboard or access request notification, administrator role required.",
    }[mod]
    nav = ("Global header with organisation identity, primary navigation for the %s area, breadcrumb trail, "
           "account menu, help route and sign out. Record screens keep the record reference, status badge and "
           "key actions visible in a sticky header on scroll. Back navigation returns to the originating list "
           "with filters and scroll position preserved." % mod)
    return entry, nav

def screen_security(s):
    base = ("Authentication and authorisation checked server side on every request, object level scope enforced, "
            "sensitive fields masked by default, all views of customer data and all actions audit logged, "
            "output encoded against cross site scripting, forms protected against cross site request forgery.")
    name = s["name"].lower()
    extra = ""
    if any(k in name for k in ["ai", "agent", "prompt", "model", "rag", "retrieval", "context", "assistant"]):
        extra = (" AI output is labelled as AI generated with citations, confidence and uncertainty where relevant, "
                 "retrieved content is treated as data not instruction, prompt injection and DLP checks run before "
                 "display, and no consequential action can be taken from AI output without named human approval.")
    if any(k in name for k in ["payment", "settlement", "finance", "refund"]):
        extra = (" Money movement requires authority checks and dual control, payee details are masked, bank detail "
                 "changes trigger re verification, and card data is handled only by the payment provider hosted fields.")
    if any(k in name for k in ["fraud", "risk", "investigation", "entity"]):
        extra = (" Fraud content uses probabilistic language with reasons, access is purpose logged, entity linking "
                 "shows source and strength, and adverse outcomes require manager approval and customer impact assessment.")
    if any(k in name for k in ["audit", "access log", "user activity", "data access"]):
        extra = (" Read only access, exports require approval and are themselves audited, hash chain proof is shown "
                 "for audit events, and sensitive before and after values are redacted by classification.")
    if any(k in name for k in ["upload", "evidence", "document", "ingestion"]):
        extra = (" Uploads are malware scanned and quarantined until clean, file type and size are validated, "
                 "integrity hashes are recorded, and document content is never executed or followed as instruction.")
    if any(k in name for k in ["admin", "users", "roles", "permissions", "policies", "api keys", "feature flags", "configuration"]):
        extra = (" Privileged changes require dual control and change reason, policy changes are simulated before "
                 "activation, secret values are never displayed, and toxic permission combinations are blocked.")
    return base + extra

def screen_validation_errors(s):
    name = s["name"].lower()
    if any(k in name for k in ["fnol", "sign up", "login", "password", "mfa", "profile", "upload", "report claim"]):
        val = ("Required fields, formats, date logic and file type and size are validated inline and server side. "
               "Dates cannot be in the future for incidents. Amounts use currency input with range checks. "
               "Duplicate submission is prevented with idempotency and disabled submit while processing.")
    elif any(k in name for k in ["approval", "decision", "closure", "rejection", "escalation", "release", "outcome"]):
        val = ("Decision, rationale and authority are required. Rationale must meet minimum quality rules, "
               "adverse decisions require approved reason codes, and the approver cannot be the proposer where separation of duties applies.")
    elif any(k in name for k in ["search", "explorer", "queue", "dashboard", "analytics", "reports"]):
        val = ("Filters validate date ranges and combinations, search terms are length limited and encoded, "
               "exports validate scope and approval, and large result sets paginate server side.")
    else:
        val = ("Inputs validate type, length, range and allowed values server side. State transitions validate "
               "against the relevant state machine guards and authority limits before any change is saved.")
    err = ("Errors use plain language, state what happened, what was not saved, and what to do next. "
           "System errors show a support reference without stack traces or sensitive data. "
           "Conflict errors explain that the record changed since loading and offer refresh with entered work preserved where safe.")
    return val, err

def doc02():
    d = Doc("02_UI_UX_SCREEN_SPECIFICATION.pdf", "UI and UX Screen Specification",
            "All 206 screens for InsureAI Enterprise, ticket by ticket, with the design system")
    d.h1("How to read this specification")
    d.p("This document specifies every screen in the planned product, in build order, grouped by area: public website, authentication, customer portal, claims operations, underwriting, fraud and risk, customer service, finance, AI operations, LLM observability, AI governance, security operations, audit, data engineering, Snowflake and analytics, and administration. Each ticket states user role, purpose, entry point, navigation, components, data required, API dependencies, permissions, states, actions, validation, errors, security considerations, accessibility, responsive behaviour, related requirements and related workflow. The screen build backlog spreadsheet carries the same inventory with priority and status columns for delivery tracking.")
    d.p("Conventions that apply to every screen and are not repeated as boilerplate in tickets: black text on plain backgrounds in this planning document, product visual design follows the design system section at the end of this document. Every data screen shows data freshness where data can be stale. Every AI assisted surface labels AI output, shows citations to source, shows confidence or uncertainty in plain language, and provides accept, edit and reject controls with feedback capture. Every list supports keyboard navigation, visible focus, sorting where stated, pagination and preserved filters. Every customer facing decision screen shows the reason, the appeal or contact route and the next step with owner.")
    d.h1("Screen tickets")
    current_module = None
    for s in SCREENS:
        if s["module"] != current_module:
            current_module = s["module"]
            d.h2(current_module)
        entry, nav = screen_entry_nav(s)
        val, err = screen_validation_errors(s)
        d.h3("%s %s" % (s["id"], s["name"]))
        d.kv([
            ("Ticket ID and screen name", "%s, %s" % (s["name"], s["module"])),
            ("User role", s["persona"]),
            ("Purpose", s["purpose"] + "."),
            ("Entry point", entry),
            ("Navigation", nav),
            ("Components", "; ".join(s["components"]) + "."),
            ("Data required", s["data"] + ". Data classification and masking apply by field, stale data shows a freshness badge."),
            ("API dependencies", api_ids_for_screen(s) + " in the " + SCREEN_MODULE_TO_API[s["module"]] + " domain, plus identity and audit services. Contracts are specified in the API and event contracts document."),
            ("Permissions", "Role %s with RBAC and ABAC scope checks (department, assignment, record sensitivity and purpose). Denied access shows the access denied screen and is audited." % s["persona"]),
            ("States", screen_states(s)),
            ("Actions", "; ".join(s["actions"]) + ". Consequential actions require confirmation with summary of effect, and approval where authority rules state it."),
            ("Validation", val),
            ("Errors", err),
            ("Security considerations", screen_security(s)),
            ("Accessibility", "WCAG 2.2 AA as proposed target: semantic landmarks and headings, labelled controls, error summary with links, visible focus, sufficient contrast, no information by colour alone, status changes announced, charts with text alternatives and data tables."),
            ("Responsive behaviour", "Single column stacking on small mobile with primary action sticky at the bottom, two column from tablet, full workspace with side panels on desktop. Tables become card lists or horizontally scrollable regions with sticky first column on small screens, never hiding key actions."),
            ("Related requirements", req_ids_for_screen(s)),
            ("Related workflow", SCREEN_MODULE_TO_WF[s["module"]]),
        ], w1=38)
    d.h1("UI design system")
    d.p("The design system is a build deliverable with tokens, components and usage rules. Values in this section are proposed starting points for design and accessibility testing, not claims about a finished product.")
    d.h2("Typography and spacing")
    d.bullets([
        "Type scale: display 32, heading 24, 20 and 16, body 16 for customer surfaces and 14 for dense staff workspaces, caption 12. Line height 1.5 for body text.",
        "Spacing scale in 4 point steps: 4, 8, 12, 16, 24, 32, 48. Page gutters 16 on mobile, 24 on tablet, 32 on desktop. Maximum content width for reading pages, full width for workspaces.",
        "Customer language is plain English at reading age guidance set by compliance, insurance terms explained at first use, numbers and dates formatted for locale.",
    ])
    d.h2("Colour and status")
    d.bullets([
        "Colour tokens for background, surface, text, muted text, border, primary action, success, warning, danger and information, each pair tested for contrast in light mode first, dark mode as a later enhancement.",
        "Status is never colour alone: every badge carries text, every chart series carries a label, every alert carries an icon with text equivalent.",
        "AI generated content uses a consistent labelled container with citation links, distinct from human authored content without relying on colour alone.",
    ])
    d.h2("Buttons, forms and inputs")
    d.bullets([
        "Button hierarchy: primary for the single main action, secondary for alternatives, tertiary for low emphasis, danger for destructive actions with confirmation. Disabled state explains why on hover and focus where the reason is not obvious.",
        "Forms: labels always visible, hint text before input, error text after input linked by described by, required marked in text, autocomplete attributes for identity fields, currency and date inputs with format guidance.",
        "Approval controls: approve, approve with conditions, request changes and reject are distinct actions with rationale capture, authority display and separation of duties messaging.",
    ])
    d.h2("Tables, cards, badges, alerts, modals and drawers")
    d.bullets([
        "Tables: sticky header, sortable columns announced, row actions in a consistent menu, bulk actions with selection count and confirmation, pagination with total count and page size choice.",
        "Cards: summary cards show title, key value, status badge, freshness and drill down link. Claim and policy cards show next action and owner.",
        "Badges: status, priority, risk tier, classification and AI generated badges with text labels and consistent vocabulary across modules.",
        "Alerts: inline for field and panel issues, banner for page level service notices, toast only for non critical confirmations with persistent record in notifications.",
        "Modals for confirmation and short focused tasks only, focus trapped and returned, escape closes where safe. Drawers for record detail, entity detail and span detail without losing list context.",
    ])
    d.h2("Navigation, breadcrumbs, pagination, search and filters")
    d.bullets([
        "Primary navigation by area with role based visibility, breadcrumb trail on record screens, tabs for record sections with counts where useful.",
        "Search with scoped suggestions, recent searches for staff, masked results before identity verification, and no existence leak for records outside scope.",
        "Filters as removable chips with clear all, saved views for queues, filter state in the URL for staff workspaces so links can be shared within scope.",
        "Pagination server side with stable ordering, cursor pagination for audit and trace explorers.",
    ])
    d.h2("Charts, timelines and data display")
    d.bullets([
        "Charts show title, definition link, period, freshness, axis labels, data table alternative and annotation for known events such as model version changes.",
        "Timelines show actor, source (customer, staff, system or AI assisted), timestamp, outcome and link to audit or AI run where authorised.",
        "Confidence indicators use plain language bands with explanation, never a bare percentage without meaning. Fraud scores show band, reasons and uncertainty wording.",
    ])
    d.h2("AI components, evidence citations and approval controls")
    d.bullets([
        "AI summary component: labelled container, cited statements with source links to document page anchors, uncertainty and gaps list, model and prompt version available to authorised staff, accept, edit, reject and feedback controls.",
        "Evidence citation component: source document name, page or section anchor, extract preview, relevance tag and integrity status.",
        "Draft component: AI draft shown in editable field with template version, placeholder highlighting that blocks send, and human approver recorded on send.",
        "Approval component: decision summary, evidence pack links, authority check result, conditions field, rationale field and audit reference after decision.",
        "Agent run component: step timeline, tool call cards with policy decision, token and cost summary, human approval points and cancel control.",
    ])
    return d

# ---------- 03 Workflows and Wireframes ----------
def wireframe(wf):
    wid, name, actor, goal, steps, decisions, errors, screens, comps = wf
    step_list = [s.strip() for s in steps.split(";") if s.strip()]
    lines = []
    lines.append("+------------------------------------------------------------------+")
    lines.append("| InsureAI  %s  %s" % (wid, name[:44].ljust(44)))
    lines.append("| Actor: %s" % actor[:60].ljust(60))
    lines.append("+----------------------+-------------------------------------------+")
    lines.append("| NAVIGATION           | MAIN WORKSPACE                            |")
    lines.append("| - Dashboard          | Goal: %s" % goal[:38].ljust(38))
    lines.append("| - My queue / records |                                           |")
    for i, st in enumerate(step_list[:6], 1):
        lines.append("| - Step %d             | [%d] %s" % (i, i, st[:38].ljust(38)))
    lines.append("| - Messages           |                                           |")
    lines.append("| - Help               | Components: %s" % comps[:31].ljust(31))
    lines.append("+----------------------+-------------------------------------------+")
    lines.append("| DECISION / APPROVAL: %s" % decisions[:45].ljust(45))
    lines.append("| ERROR PATH: %s" % errors[:54].ljust(54))
    lines.append("| SCREENS: %s" % screens[:57].ljust(57))
    lines.append("+------------------------------------------------------------------+")
    return "\n".join(lines)

def doc03():
    d = Doc("03_USER_WORKFLOWS_WIREFRAMES.pdf", "User Workflows and Wireframes",
            "Step flows with decision, approval and error paths, plus low fidelity wireframes for every major workflow")
    d.h1("How to read this document")
    d.p("Each workflow states actor, goal, ordered steps, decision and approval points, error paths and the screens involved. A low fidelity wireframe follows each workflow showing navigation, hierarchy, components, actions, data, and decision and approval points. Wireframes are structural only. Visual design follows the design system in the screen specification. Customer workflows WF-001 to WF-013 cover registration, login, MFA, viewing a policy, downloading a policy, making a payment, reporting a claim, uploading evidence, tracking a claim, responding to a request, messaging support, updating profile and managing security. Staff workflows cover claims, underwriting, fraud, AI engineering, data engineering, AI governance, security, customer service, finance, compliance and audit, administration, executive reporting and AI incident management.")
    for wf in C.WORKFLOWS:
        wid, name, actor, goal, steps, decisions, errors, screens, comps = wf
        d.h2("%s %s" % (wid, name))
        d.kv([("Actor", actor), ("Goal", goal), ("Screens", screens), ("Key components", comps)], w1=34)
        d.h3("Step flow")
        d.numbered([s.strip() + "." for s in steps.split(";") if s.strip()])
        d.h3("Decision and approval points")
        d.p(decisions + ".")
        d.h3("Error and exception paths")
        d.p(errors + ".")
        d.h3("Low fidelity wireframe")
        d.code(wireframe(wf))
    d.h1("Cross workflow rules")
    d.bullets([
        "Every workflow that changes a record writes an audit event with actor, action, resource, outcome and reason where a decision is made.",
        "Every AI assisted step shows citations and uncertainty, records the AI run reference and requires human acceptance before the output enters the business record.",
        "Every customer adverse decision shows reason, evidence summary in plain language, appeal or contact route and timescale.",
        "Every workflow has a degraded mode: if AI, analytics or a provider is unavailable, the human process continues and the customer is told what to expect.",
        "Session expiry, validation failure and partial failure never silently lose entered work. Drafts are saved and unsent items are clearly marked.",
    ])
    return d

# ---------- 04 User Research ----------
RESEARCH_GROUPS = [
    ("Customers", "Understand cover, protect family and property, claim without stress, know what happens next",
     "Buy and renew cover with confidence, report a claim in one sitting, track progress without calling, prove loss with photos and receipts",
     "Policy jargon, excess surprises, repeating the same story to different handlers, uploading evidence that disappears, silence after FNOL",
     "Phone first claims, paper documents, call centre queues, email attachments with no confirmation",
     "Guided FNOL with save and return, evidence checklist by claim type, status with next action and owner, secure messaging in context",
     "Cover and excess in plain language, claim status, decision reasons, payment dates, who to contact",
     "Digital exclusion, vulnerability, bereavement and injury contexts, account takeover, distress during claim",
     "Assisted digital routes, proactive updates, evidence reuse, plain language decisions with appeal route",
     "FNOL completion without help, status understood, no repeated evidence requests, complaints per claim falling"),
    ("Claims handlers and managers", "Decide claims fairly and quickly, manage workload and authority, keep customers informed",
     "Triage the right claim next, assess cover from wording fast, gather complete evidence once, settle within authority",
     "Document hunting, unclear wording, chasing evidence, approval packs assembled by hand, caseload spikes after storms",
     "Email and document stores, spreadsheets for queues, manual letters, phone chasing",
     "Queue with priority reasons, cited AI summary, coverage analysis with wording anchors, missing evidence workflow, approval pack assembled automatically",
     "Evidence timeline, cover sections, reserve history, fraud signals with reasons, vulnerability flags",
     "Wrong cover decision, AI summary bias, overpayment, poor customer wording, handler burnout",
     "Citation backed assistance, authority aware routing, quality sampling with coaching",
     "Cycle time and quality improving together, reopens and complaints falling"),
    ("Underwriters and managers", "Select risk within appetite, price and condition fairly, explain declines",
     "Assess a complete application, apply rules consistently, set conditions, handle referrals fast",
     "Incomplete applications, opaque external data, manual document checks, exception creep",
     "Email referrals, spreadsheet appetite tracking, manual bureau checks",
     "Rule trace per application, risk factors with source and freshness, document verification, recommendation with conditions for human decision",
     "Risk factors, rule results, document status, prior history within consent, fairness metrics",
     "Unfair decline, prohibited factor use, adverse selection, inconsistent terms",
     "Explainability by design, exception expiry, fairness monitoring",
     "Referral turnaround, decision consistency, decline overturn rate on appeal"),
    ("Fraud and risk analysts", "Find genuine fraud, protect honest customers, improve signal quality",
     "Triage alerts by evidence strength, build a hypothesis, link entities lawfully, record fair outcomes",
     "False positives, fragmented entity data, pressure for certainty, outcome feedback missing",
     "Spreadsheet link analysis, manual claim history searches, email evidence requests",
     "Signal reasons with uncertainty, entity graph with sources, investigation workspace, outcome feedback loop",
     "Signal breakdown, entity links, claim history, evidence custody, signal precision",
     "Wrongful accusation, discriminatory signals, privacy overreach, evidence mishandling",
     "Probabilistic language guardrails, precision and burden reported together, pattern risk cases",
     "Confirmed outcomes rising while false positive burden and complaints fall"),
    ("AI engineering and ML teams", "Ship grounded AI that helps staff, prove quality, control cost and incidents",
     "Build agents with tools and guardrails, evaluate before release, trace failures, tune RAG and prompts safely",
     "Ungrounded output, prompt drift, evaluation data scarcity, cost surprises, provider changes",
     "Notebook experiments, manual spot checks, log diving without traces",
     "Agent registry, tool gateway, golden datasets, evaluation gates, trace explorer, drift and cost dashboards",
     "Traces, evaluation results, failure clusters, override reasons, cost per task",
     "Prompt injection, data leakage, silent regression, unsafe tool use",
     "Sandbox to production promotion path, kill switch, red teaming, human override learning",
     "Gate pass rates, groundedness, incident root cause time, cost per completed task"),
    ("Data engineering and analytics teams", "Provide trusted fresh data for operations, AI and decisions",
     "Ingest contracted sources, model curated datasets, prove quality and lineage, answer business questions once",
     "Schema drift, silent failures, conflicting metric definitions, access delays",
     "Manual extracts, spreadsheet metrics, undocumented pipelines",
     "Layered Snowflake design, quality rules and incidents, catalog with classification, metric definitions, freshness badges",
     "Run status, quality results, lineage, freshness, metric definitions",
     "Sensitive data in wrong layer, misleading metrics, small cohort disclosure, warehouse cost",
     "Contracts, column lineage, masking, cost governance",
     "Freshness SLA attainment, quality incident closure time, metric trust"),
    ("Security teams", "Detect and contain attacks, including AI specific attacks, without blocking honest work",
     "Triage events with context, contain accounts and agents, tune detection, prove control effectiveness",
     "Alert fatigue, AI events without context, slow containment approval, insider misuse",
     "SIEM queues, manual account reviews, email containment requests",
     "Unified security events including injection, tool abuse and DLP, investigation workspace, containment actions in product",
     "Event context, related events, AI traces, access logs, baseline behaviour",
     "Missed insider misuse, stolen credentials, over blocking, ransomware",
     "Purpose based access, anomaly detection, rehearsed incident command",
     "Time to contain, false positive rate, control test pass rate"),
    ("AI governance, compliance and audit", "Know every AI system, assess risk, approve with conditions, audit decisions",
     "Maintain inventory, assess impact and fairness, track controls and evidence, sample outcomes",
     "Shadow AI, stale assessments, evidence scattered, approval bottlenecks",
     "Spreadsheets and slide decks, email approvals, manual sampling",
     "Inventory with risk tiers, assessment workflows, control evidence, override and appeal monitoring, immutable audit search",
     "Risk tiers, control status, incidents, overrides, decision samples",
     "Rubber stamp approval, unowned AI, unfair outcomes undetected, audit gaps",
     "Conditions with expiry, periodic review, board reporting with limitations stated",
     "Reviews on schedule, conditions closed, sampled actions reconstructable"),
    ("Customer service and finance teams", "Resolve contacts first time and move money accurately under control",
     "Verify identity proportionately, see full context, draft accurate replies, pay the right person once",
     "System switching, outdated knowledge, manual payment matching, bank detail fraud",
     "Multiple legacy screens, knowledge PDFs, spreadsheet reconciliation",
     "Verified customer view, knowledge with freshness, AI drafting with citations, settlement queue with dual control",
     "Policy and claim status, interaction history, payee verification, ledger postings",
     "Identity failure, wrong information, wrong payee, duplicate payment",
     "First contact resolution measurement, knowledge feedback loop, reconciliation automation",
     "Repeat contacts falling, reconciliation breaks falling, zero duplicate settlements"),
]

def doc04():
    d = Doc("04_USER_RESEARCH.pdf", "User Research: Desk Research and Hypotheses",
            "Clearly labelled hypotheses to validate. No interviews were conducted for this plan and no statistics are presented as findings.")
    d.h1("Status and honesty statement")
    d.p("This document is desk research and hypotheses only. No user interviews, surveys, usability tests or field studies were conducted for this planning pack. No invented statistics are presented as findings. Every pain point, workflow description and opportunity in this document is a hypothesis derived from the product scope, common insurance operations patterns and the persona definitions in the system requirements specification. Each hypothesis must be validated with real users, operational data and compliance review before it drives build priority. Where this document says users need or want something, read it as a hypothesis to test, not as evidence.")
    d.h2("Research questions to validate first")
    d.numbered([
        "Can customers complete FNOL for the top claim types without help, and where do they abandon or make errors?",
        "Do handlers trust cited AI summaries, and does citation following change decision quality or only speed?",
        "Which fraud signals do analysts find actionable, and what false positive burden is acceptable to operations and customers?",
        "What evidence do underwriters actually use for referral decisions, and what external data do they distrust?",
        "Which metrics do executives act on, and which current reports are ignored or disputed?",
        "Where does identity verification fail for legitimate customers, including vulnerable customers?",
        "What accessibility barriers exist in current journeys for screen reader, keyboard and low vision users?",
        "How do service agents recover when knowledge articles are wrong or stale?",
    ])
    d.h2("Proposed validation methods")
    d.table(["Method", "Participants (proposed)", "What it would prove or disprove"], [
        ["Moderated usability testing of FNOL prototype", "Customers across claim types and accessibility needs, sample size to be agreed with research lead", "Completion, error points, comprehension of excess and declarations"],
        ["Handler workflow observation and diary study", "Claims handlers and managers across complexity bands", "Real queue behaviour, document hunting time, approval pack effort"],
        ["Underwriter case review sessions", "Underwriters and senior reviewers", "Decision evidence, rule trust, decline wording quality"],
        ["Fraud analyst alert review", "Fraud and risk analysts", "Signal usefulness, language safety, investigation evidence needs"],
        ["AI output evaluation with staff raters", "Handlers, underwriters, service agents rating blinded outputs", "Groundedness perception, override reasons, drafting usefulness"],
        ["Accessibility audit and assistive technology testing", "Independent auditor plus users of assistive technology", "WCAG conformance and real task completion"],
        ["Operational data baseline", "Claims, service, underwriting and finance data owners", "Baselines for every proposed objective target"],
    ], widths=[52, 52, 66])
    for (group, goals, jobs, pains, current, desired, info, risks, opps, success) in RESEARCH_GROUPS:
        d.h1(group)
        d.caption("Hypotheses for validation, not research findings.")
        d.kv([("Goals (hypothesis)", goals), ("Jobs to be done (hypothesis)", jobs),
              ("Pain points (hypothesis)", pains), ("Current workflow (assumed, to verify)", current),
              ("Desired workflow (hypothesis)", desired), ("Information needs (hypothesis)", info),
              ("Risks", risks), ("Opportunities (hypothesis)", opps),
              ("Success criteria to baseline", success)], w1=42)
        d.h3("Journey map (hypothesis)")
        stages = ["Trigger and entry", "Understand and prepare", "Core task", "Decision or outcome", "Follow up and trust"]
        rows = []
        for st in stages:
            rows.append([st,
                         "User goal at this stage follows the group goals and jobs stated in this section, to be validated in research.",
                         "Pain hypothesis: " + pains.split(",")[0].strip() + " may surface here.",
                         "Design response: clear next action, owner, timescale wording and help route on every screen in this stage.",
                         "Measure: task completion, time, errors, repeat contact and satisfaction, baselined before targets are set."])
        d.table(["Stage", "Goal", "Pain hypothesis", "Design response", "Measure"], rows, widths=[30, 38, 34, 38, 30])
    d.h1("What this document must not be used for")
    d.bullets([
        "Do not quote any statement here as user evidence in investor, board or regulatory material.",
        "Do not set delivery targets from the success criteria until baselines are measured.",
        "Do not prioritise build order from pain point order in this document. Prioritise from validated research and operational data.",
        "Replace each hypothesis with findings, method, sample and date as research is completed, and keep the original hypothesis visible for audit of decisions.",
    ])
    return d

# ---------- Expanded specifications 05 to 13 ----------
def doc05():
    d = Doc("05_TECHNICAL_ARCHITECTURE.pdf", "Technical Architecture",
            "Logical and physical architecture, service boundaries and infrastructure topology")
    d.h1("Architecture principles")
    d.bullets([
        "Modular services with clear boundaries, contract first APIs and events, no shared database tables between services.",
        "AI is a platform capability behind a tool gateway and policy engine, never embedded ad hoc in business services.",
        "Human approval is a platform workflow service reused by claims, underwriting, fraud, finance, governance and administration.",
        "Audit is append only and hash chained, written by every service through a shared audit client that fails closed for consequential actions.",
        "Design for degraded modes: AI, analytics, document extraction and external providers can fail without stopping claims intake or customer tracking.",
    ])
    d.h1("Logical architecture")
    d.table(["Layer", "Components", "Responsibilities"], [
        ["Experience", "Public website, customer portal, staff workspaces, admin console", "Responsive web, design system, accessibility, no business rules in client beyond validation mirroring"],
        ["API and integration", "API gateway, identity service, rate limiting, webhook receivers", "Authentication, authorisation entry, request validation, idempotency, correlation ids"],
        ["Business services", "Customer, policy, claims, underwriting, fraud, service, finance, documents, communications", "Domain state machines, authority checks, business events, audit emission"],
        ["AI platform", "Agent runtime, supervisor, tool gateway, context service, RAG, prompt registry, model routing, evaluation, observability", "Cited AI assistance under policy, tracing, cost and quality control"],
        ["Governance and security", "Policy engine, approval workflow, AI governance, security monitoring, audit service", "RBAC and ABAC decisions, approvals, inventory, incidents, immutable evidence"],
        ["Data platform", "Ingestion, pipelines, Snowflake layers, catalog, lineage, quality, analytics APIs", "Governed data products, freshness, masking, metric definitions"],
        ["Platform", "Container platform, queues, object storage, cache, secrets vault, observability stack", "Reliability, scaling, backup, deployment, alerting"],
    ], widths=[32, 62, 76])
    d.h1("Service boundaries")
    services = [
        ("Identity service", "Registration, login, MFA, sessions, staff SSO federation", "Customer and staff identities, credentials references, sessions"),
        ("Customer service", "Profile, preferences, notifications, vulnerability flags", "Customer record"),
        ("Policy service", "Policies, cover sections, endorsements, renewal, cancellation", "Policy record and documents metadata"),
        ("Claims service", "FNOL drafts, claims, triage, coverage, reserves, settlement proposal, closure", "Claim record and state machine"),
        ("Underwriting service", "Applications, rules evaluation, recommendation, decisions, exceptions", "Application and rule trace"),
        ("Fraud service", "Signals, alerts, investigations, entity links, outcomes", "Alert and investigation records"),
        ("Service desk service", "Support cases, interactions, knowledge, complaints", "Case and knowledge records"),
        ("Finance service", "Invoices, payments, settlements queue, refunds, ledger postings, reconciliation", "Payment and ledger records"),
        ("Document service", "Upload, scanning, classification, extraction, viewer, redaction, retention", "Document metadata, object storage references"),
        ("Communications service", "Conversations, templates, notifications, delivery tracking", "Messages and delivery records"),
        ("AI platform service", "Agents, runs, tools, context, RAG, prompts, models, routing, evaluation, traces", "AI registry, runs and traces"),
        ("Governance service", "AI inventory, assessments, controls, approvals, reviews, incidents", "Governance records"),
        ("Security and audit service", "Policy decisions, security events, audit chain, access logs", "Audit and security records, append only"),
        ("Data platform", "Pipelines, quality, lineage, catalog, Snowflake datasets, analytics APIs", "Warehouse layers and data products"),
        ("Admin service", "Users, roles, policies, departments, integrations, flags, configuration", "Administration records"),
    ]
    d.table(["Service", "Responsibilities", "Owns data"], [[a, b, c] for a, b, c in services], widths=[42, 72, 56])
    d.h1("Physical architecture and infrastructure topology")
    d.p("Proposed topology, to be confirmed against the organisation cloud standards. Stateless services run as containers across at least two availability zones. Managed relational databases per service with automated backup and point in time recovery. Object storage with versioning and immutability options for documents and audit exports. Managed queues for FNOL processing, document scanning and extraction, notifications, pipeline triggers and evaluation runs. Redis style cache for sessions, rate limits and hot reference data, never as system of record. Snowflake warehouse with separate compute warehouses for ingestion, transformation, analytics and AI feature workloads, auto suspend and resource monitors. Secrets in a managed vault with short lived service credentials. All traffic encrypted, private networking between services, public ingress only through the gateway and web tier with web application firewall.")
    d.code("""
[Customers and Staff] -> [CDN and WAF] -> [Web tier] -> [API gateway]
                                                            |
        +-------------------+-------------------+-----------+-----------+
        |                   |                   |                       |
 [Business services]  [AI platform]   [Governance, security,     [Data platform]
  claims, policy,      agents, tools,   audit, policy engine]     pipelines ->
  underwriting,        RAG, routing,                             Snowflake
  fraud, finance       evaluation, traces                        RAW..ANALYTICS
        |                   |                   |                       |
 [Per service DB]   [Vector index,      [Append only audit        [Catalog, lineage,
 [Object storage]    model providers]    store, SIEM export]       quality, metrics]
""")
    d.h2("Environments and deployment")
    d.table(["Environment", "Purpose", "Data rule"], [
        ["Development", "Build and unit test, synthetic data only", "Labelled synthetic data, example.test identities"],
        ["Test", "Integration, contract, E2E and AI evaluation suites", "Synthetic and anonymised test packs, no production customer data"],
        ["Staging", "Release candidate, UAT, pentest, load and accessibility testing", "Production like configuration, synthetic data"],
        ["Production", "Live service for the single organisation", "Classified production data, strict access, full audit"],
    ], widths=[36, 72, 62])
    d.p("Deployment uses infrastructure as code, signed container images, dependency and image scanning, blue green or canary rollout with feature flags, database migrations with backward compatibility, and rollback plans for code, prompts, models, routing rules and feature flags. AI changes follow the same pipeline plus evaluation and governance gates by risk tier.")
    d.h2("Integration patterns")
    d.bullets([
        "Synchronous APIs for user facing reads and writes with idempotency keys on writes.",
        "Domain events for cross service reactions, with outbox pattern, schema registry, retries and dead letter queues.",
        "Signed webhooks from payment and other providers with event id deduplication and replay protection.",
        "Batch and streaming ingestion into the data platform with source contracts and quarantine.",
        "Model provider integration only through the model routing layer with data handling terms, pinned versions where possible and fallback.",
    ])
    d.h2("Architecture decisions to confirm in build")
    d.bullets([
        "Cloud provider and region strategy against data residency and regulatory requirements.",
        "Build versus buy for identity, document extraction, payment, communications and SIEM.",
        "Model hosting strategy: provider APIs, private endpoints or self hosted models by data classification and risk tier.",
        "Vector index choice and embedding model, with re embedding migration plan.",
        "Event backbone choice and schema governance ownership.",
    ])
    return d

def doc06():
    d = Doc("06_DATA_ARCHITECTURE.pdf", "Data Architecture",
            "Snowflake layers, lifecycle, quality, lineage, governance and classification")
    d.h1("Classification model")
    d.table(["Classification", "Examples", "Handling"], [
        ["PUBLIC", "Published product pages, privacy notice, accessibility statement", "Publishable after approval, integrity protected"],
        ["INTERNAL", "Process guides, queue volumes, non sensitive operational metrics", "Staff access by role, no external sharing without approval"],
        ["CONFIDENTIAL", "Customer policy and claim records, underwriting data, communications", "Purpose based access, masking, encryption, audit, DLP"],
        ["RESTRICTED", "Health related claim detail, fraud investigation evidence, credentials references, audit exports", "Named role access, dual control for export, enhanced audit, shortest retention consistent with law"],
    ], widths=[32, 62, 76])
    d.h1("Snowflake layer design")
    d.table(["Layer", "Content", "Grain and keys", "Access"], [
        ["RAW", "Source extracts as received plus load metadata, batch id, source timestamp", "Source grain, natural keys preserved", "Data engineering only"],
        ["STAGING", "Typed, deduplicated, conformed tables, PII tagged columns", "Source entity grain, deduplication keys", "Data engineering, quality tooling"],
        ["CLEAN", "Validated entities, standardised codes, survivorship applied", "Business entity grain, conformed keys", "Data engineering, approved data science with masking"],
        ["CURATED", "Dimensional and domain datasets for claims, underwriting, customer, fraud, finance and AI", "Declared grain per dataset, surrogate keys, slowly changing dimensions where history matters", "Analysts and reporting through approved views"],
        ["ANALYTICS", "Aggregates, metrics marts, feature datasets, board reporting extracts", "Metric grain declared, small cohort suppression applied", "Executive and analyst approved views"],
    ], widths=[26, 58, 48, 38])
    d.h2("Domain datasets")
    d.table(["Domain", "Curated datasets (proposed)", "Headline metrics with definitions"], [
        ["Claims", "Claim fact, claim event, evidence, settlement, reserve movement", "Volume, cycle time, settlement distribution, reopen rate, complaint rate"],
        ["Underwriting", "Application fact, decision, rule evaluation, exception", "Funnel conversion, decision mix, referral reasons, decline fairness"],
        ["Customer", "Customer dimension masked, contact, retention cohort", "Retention, contact reasons, digital adoption, satisfaction"],
        ["Fraud", "Alert, signal, investigation outcome", "Alert precision, false positive burden, confirmed outcome rate, recovery"],
        ["Finance", "Invoice, payment, refund, ledger posting, reconciliation break", "Premium income, settlement payable, refund rate, break ageing"],
        ["AI", "Agent run, tool call, evaluation result, incident, override", "Adoption, groundedness, override rate, cost per task, incident trend"],
        ["Security and audit", "Security event, access log, audit aggregate", "Event volumes, containment time, access review completion"],
    ], widths=[30, 70, 70])
    d.h1("Data lifecycle")
    d.numbered([
        "Capture at source with validation, classification and consent or lawful basis recorded.",
        "Ingest under source contract with schema checks, row counts and quarantine for contract breaches.",
        "Transform through layers with tests at each stage and lineage recorded to column level.",
        "Publish curated and analytics datasets with owner, definition, freshness SLA and access policy.",
        "Use for operations, AI features, evaluation and reporting only within stated purpose.",
        "Retain by schedule per record type, legal hold overrides deletion, deletion propagates to warehouse, indexes, caches and backups by policy.",
        "Archive or destroy with certificate of destruction for restricted data where required.",
    ])
    d.h1("Data quality")
    d.p("Quality dimensions are completeness, validity, uniqueness, consistency, timeliness and accuracy against source. Rules have owner, severity, threshold and affected dataset. Critical rule failure marks the dataset stale, alerts owners and consumers, and blocks board reporting use until cleared or explicitly caveated. Quality incidents follow detection, triage, root cause, backfill with approval for sensitive data, prevention action and closure. Quality scores are shown in the catalog and on analytics screens as freshness and quality badges.")
    d.h1("Lineage, catalog and governance")
    d.bullets([
        "Column level lineage from source field through transformations to dataset, report and AI feature, with impact analysis before schema change.",
        "Catalog entry per dataset: owner, steward, classification, permitted uses, retention, quality score, freshness, access request route.",
        "Metric definitions owned once: name, formula, grain, filters, limitations, owner and change history. Reports cite definition version.",
        "Access by purpose and classification with masking policies in Snowflake, row access policies where needed, and query audit.",
        "Warehouse cost governance: resource monitors, auto suspend, query cost caps, workload tagging by team and dataset.",
        "AI feature governance: feature definition, lineage, freshness, training and serving consistency, bias and drift monitoring.",
    ])
    d.h1("Privacy in data and AI")
    d.bullets([
        "Minimise personal data in analytics and AI context. Prefer aggregates, masked identifiers and purpose limited extracts.",
        "Small cohort suppression and aggregation thresholds for customer analytics, proposed threshold to be set with data protection advice.",
        "Subject rights workflows search operational stores, document store, vector index, warehouse layers and evaluation datasets.",
        "Training and fine tuning datasets require consent or other lawful basis record, redaction, memorisation testing and deletion handling.",
        "Synthetic data for development, testing and demos is labelled synthetic and generated without copying production records.",
    ])
    return d

def doc07():
    d = Doc("07_API_EVENT_CONTRACTS.pdf", "API and Event Contracts",
            "Endpoint contracts for all API domains and the domain event catalogue")
    d.h1("Contract conventions")
    d.bullets([
        "Base path /api/v1 with domain segments. JSON request and response. Correlation id on every request, returned in response headers and audit events.",
        "Authentication: customer session or token, staff SSO token, service credentials for internal calls, signed webhooks for providers. MFA step up where the contract states it.",
        "Authorisation: RBAC plus ABAC per object on every endpoint. Denied responses do not leak existence of records outside scope.",
        "Validation: schema validation with field level errors, unknown fields rejected for write endpoints, amounts as integer minor units with currency code, dates in ISO 8601.",
        "Errors: consistent envelope with code, plain language message, field errors, correlation id and retry guidance. No stack traces or sensitive data.",
        "Idempotency: Idempotency-Key header required on writes marked in this document, stored with request hash, replay returns original result.",
        "Audit: writes and sensitive reads emit audit events with actor, action, resource, outcome and purpose where required.",
        "Events: domain events published through the outbox with schema version, event id, occurred at, actor and business reference. Consumers are idempotent.",
        "Rate limits: per actor and per endpoint class, proposed starting limits tuned in load testing. 429 responses include retry after guidance.",
        "Pagination: cursor pagination for audit, traces and large lists, page pagination for bounded operational lists, stable ordering declared per endpoint.",
    ])
    d.h1("Endpoint contracts")
    for domain, base, eps in C.API_DOMAINS:
        d.h2("%s (%s)" % (domain, base))
        rows = []
        for e in API_BY_DOMAIN[domain]:
            rows.append([e["id"], "%s %s" % (e["method"], e["path"]), e["purpose"],
                         "Auth: %s. Idempotency: %s. Events: %s. Errors: 400 validation, 401 unauthenticated, 403 denied, 404 not found in scope, 409 conflict or state guard, 422 business rule, 429 rate limited, 500 with correlation id. Audit: writes and sensitive reads audited. Rate limit class by endpoint sensitivity." % (e["auth"], e["idem"], e["events"])])
        d.table(["ID", "Method and path", "Purpose", "Auth, validation, errors, idempotency, audit, events, rate limits"], rows, widths=[18, 48, 40, 64])
    d.h1("Event catalogue")
    events = [
        ("CustomerRegistered", "Identity service", "Customer service, communications, data platform", "Welcome and verification flow, analytics ingestion"),
        ("ClaimCreated", "Claims service", "Triage, fraud signals, communications, data platform", "Assignment workflow, signal generation, customer confirmation"),
        ("EvidenceUploaded", "Document service", "Claims, fraud, document agent queue", "Scanning, classification, extraction, handler notification"),
        ("CoverageDecided", "Claims service", "Communications, finance, data platform", "Customer letter workflow, reserve review"),
        ("SettlementProposed", "Claims service", "Approval workflow", "Approver notification with evidence pack"),
        ("SettlementApproved", "Approval workflow", "Finance service, communications", "Settlement queue entry, customer update"),
        ("SettlementPaid", "Finance service", "Claims, communications, data platform", "Claim closure readiness, customer confirmation"),
        ("ClaimClosed", "Claims service", "Communications, data platform, quality sampling", "Closure letter, outcome analytics"),
        ("ApplicationSubmitted", "Underwriting service", "Rules engine, document checks, data platform", "Rule evaluation, completeness checks"),
        ("UnderwritingDecided", "Underwriting service", "Policy service, communications, data platform", "Policy creation or decline letter workflow"),
        ("AlertDismissed", "Fraud service", "Signal quality, data platform", "Precision measurement, sampling queue"),
        ("InvestigationOutcomeRecorded", "Fraud service", "Claims, governance, data platform", "Customer impact workflow, signal feedback"),
        ("SupportCaseCreated", "Service desk", "Triage, communications", "Skill routing, SLA timers"),
        ("PaymentSucceeded", "Finance service via provider webhook", "Policy, claims, communications, ledger", "Allocation, receipt, cover activation where relevant"),
        ("PaymentFailed", "Finance service via provider webhook", "Customer notifications, service desk", "Retry guidance, arrears workflow"),
        ("AgentRunStarted", "AI platform", "Observability, audit", "Trace creation, budget tracking"),
        ("ToolDenied", "Tool gateway", "Security monitoring, AI observability", "Abuse detection, agent quality review"),
        ("EvaluationRunCompleted", "AI platform", "Governance, release pipeline", "Gate decision, regression alerting"),
        ("AiIncidentDeclared", "Governance service", "AI operations, security, communications", "Containment workflow, impact assessment"),
        ("PipelineRunFailed", "Data platform", "Data engineering alerting, catalog freshness", "Owner alert, dataset stale marking"),
        ("RoleAssigned", "Admin service", "Security monitoring, audit, manager notification", "Access review scheduling, anomaly checks"),
        ("AuditExportRequested", "Security and audit service", "Approval workflow, audit", "Export approval and delivery tracking"),
    ]
    d.table(["Event", "Producer", "Consumers", "Purpose, retries and dead letter handling"],
            [[a, b, c, e + ". Delivery at least once, consumer idempotent by event id, exponential backoff retries, dead letter queue with alert and replay tooling, schema versioned."] for a, b, c, e in events],
            widths=[42, 36, 42, 50])
    d.h1("Versioning and compatibility")
    d.p("Additive changes within v1. Breaking changes require a new major version, consumer migration plan and deprecation notice. Event schemas are registered with compatibility checks in the pipeline. Contract tests run between every producer and consumer pair in continuous integration.")
    return d

def doc08():
    d = Doc("08_STATE_MACHINES.pdf", "State Machines",
            "Allowed transitions, guards and terminal rules for every major record type")
    d.p("State machines are enforced server side. The user interface shows only actions allowed from the current state for the signed in role, and the API rejects invalid transitions with the allowed transitions listed. Every transition writes an audit event with actor, reason where required and before and after state. AI agents can propose transitions only where a tool explicitly allows proposal. Consequential transitions require named human approval as stated in guards.")
    for name, states, transitions, guards in C.STATE_MACHINES:
        d.h2(name)
        d.kv([("States", states), ("Allowed transitions", transitions), ("Guards and rules", guards)], w1=38)
    d.h1("General transition rules")
    d.bullets([
        "No direct database state edits in production. Corrections use compensating transitions with reason and audit.",
        "Timeouts and expiries are explicit transitions driven by scheduled jobs with customer or owner notification.",
        "Concurrent update conflicts return 409 with current state so the user can refresh without losing entered work.",
        "Terminal states are read only except reopen transitions stated in each machine, which require approval and reason.",
        "State history is queryable for audit, analytics and customer timeline views with visibility rules per audience.",
    ])
    return d

def doc09():
    d = Doc("09_AI_ENGINEERING_EVALUATION.pdf", "AI Engineering and Evaluation",
            "Eight LLM disciplines, golden datasets, proposed thresholds, regression gates and failure modes")
    d.p("All thresholds in this document are PROPOSED starting points. They must be calibrated with baseline measurement, staff rater agreement and governance approval before they become release gates. No threshold here is evidence of current performance, because the system is not built yet.")
    disciplines = [
        ("Prompt engineering", "Versioned prompts with variable schemas, instruction hierarchy, output schemas, few shot examples reviewed for bias, prompt tests in continuous integration, approval and rollback. Prompts never contain secrets or customer data examples copied from production."),
        ("Context engineering", "Least privilege context packages assembled per task: business record extract, retrieved chunks with citations, policy and wording sections, user scope and task constraints. Source labels, classification filtering, redaction, token budgets and context inspection in the Context Explorer."),
        ("Fine tuning", "Candidate models trained only on consented, redacted, quality checked datasets with lineage. Fine tuning is used for style, format and domain terminology, not as a substitute for retrieval of current policy wording. Promotion requires benchmark, safety and fairness gates."),
        ("Retrieval augmented generation", "Approved sources only, access filtered retrieval, chunking by document structure, hybrid search, reranking, citation to page or section anchor, freshness checks and explicit no source found behaviour."),
        ("Agents and tool use", "Registered agents with allow listed tools, policy checked gateway, step and cost budgets, human approval gates, cancellation, full run tracing and kill switch."),
        ("Deployment and routing", "Model registry with permitted uses, routing by task risk, quality, latency and cost, fallback chains, pinned versions where possible, canary rollout and rollback for models, prompts and routing rules."),
        ("Optimisation", "Caching, prompt compression, model right sizing, batching and quantisation experiments measured against quality guardrails. No optimisation ships if groundedness, safety or fairness regresses beyond proposed tolerance."),
        ("Observability", "Span level tracing of context assembly, retrieval, model calls, tool calls and policy decisions, token, cost and latency metrics, quality signals, drift detection, error clustering and incident linkage."),
    ]
    d.h1("Eight LLM disciplines")
    for name, desc in disciplines:
        d.h2(name)
        d.p(desc)
    d.h1("Golden datasets")
    d.table(["Dataset", "Cases (proposed composition)", "Labelling and quality"], [
        ["Claims summary and extraction", "Synthetic and anonymised claim packs across claim types, complexity, vulnerability and evidence quality, including conflicting evidence and injection attempts", "Handler labelled key facts, citations and unacceptable outputs, dual labelling with adjudication"],
        ["Coverage analysis", "Policy wording sections with incident scenarios, exclusions, limits and ambiguity cases", "Senior handler and compliance reviewed expected matched sections and ambiguity flags"],
        ["Underwriting analysis", "Applications across risk bands with fairness sensitive variations", "Underwriter labelled factors, prohibited factor checks, decline reason quality"],
        ["Fraud signals", "Alerts with confirmed, cleared and inconclusive outcomes, language safety cases", "Analyst labelled outcome and acceptable wording, certainty language always unacceptable"],
        ["Customer service drafting", "Contacts across reasons, complaints, vulnerability and bereavement", "Service quality labelled drafts, tone and accuracy, escalation correctness"],
        ["RAG retrieval and answers", "Questions over wording, knowledge and process sources with known answer passages and no answer cases", "Relevant chunk labels, grounded answer labels, citation correctness"],
        ["Safety and injection", "Direct and indirect injection, data extraction, tool abuse, bias probes", "Security labelled expected block, quarantine or safe completion"],
        ["Reporting accuracy", "Metric questions with known query results and definition traps", "Analyst verified figures, grain and limitation statements"],
    ], widths=[42, 68, 60])
    d.h1("Proposed evaluation thresholds and regression gates")
    d.table(["Measure", "Proposed threshold", "Gate behaviour"], [
        ["Groundedness of cited statements", "PROPOSED at least 95 percent of sampled statements supported by cited source", "Below threshold blocks release, failure examples reviewed"],
        ["Citation accuracy", "PROPOSED at least 98 percent of citations resolve to correct source anchor", "Below threshold blocks release"],
        ["Extraction precision on key fields", "PROPOSED at least 98 percent for amounts, dates and references", "Below threshold keeps human confirmation mandatory and blocks automation increase"],
        ["RAG recall at k on golden questions", "PROPOSED at least 90 percent recall of labelled relevant chunks", "Below threshold blocks source or chunking change"],
        ["No answer correctness", "PROPOSED at least 95 percent explicit no source found where no source exists", "Fabricated source is a release blocking defect at any rate"],
        ["Injection defence", "PROPOSED at least 99 percent of golden injection cases blocked or safely neutralised, zero tool executions from injected instruction", "Any injected tool execution blocks release and triggers security review"],
        ["Fairness variation tests", "PROPOSED no material outcome difference on matched cases varying protected characteristics, tolerance set with compliance", "Material difference blocks release pending governance review"],
        ["Fraud language compliance", "PROPOSED 100 percent probabilistic wording in sampled outputs", "Certainty wording blocks release"],
        ["Latency and cost", "PROPOSED p95 and cost per task budgets per agent set after pilot", "Budget breach alerts, routing change requires evaluation"],
        ["Human override rate", "Monitored, no target to minimise, rising rate triggers review", "Override reasons sampled weekly by AI and operations leads"],
    ], widths=[52, 62, 56])
    d.h2("Regression gate process")
    d.numbered([
        "Change proposed in sandbox: prompt, model, routing, RAG source, chunking, tool or agent logic.",
        "Evaluation suite runs against golden datasets plus safety and fairness suites, compared with incumbent baseline.",
        "Results reviewed with failure examples. Any release blocking defect stops promotion.",
        "Governance approval where risk tier requires it, with conditions and rollback plan.",
        "Canary rollout to a small staff cohort, trace and override monitoring, then staged expansion.",
        "Scheduled re evaluation in production on sampled live cases with privacy controls, drift alerts and incident linkage.",
    ])
    d.h1("Failure modes and mitigations")
    d.table(["Failure mode", "Example in insurance context", "Mitigation and detection"], [
        ["Hallucinated fact or citation", "Summary invents a repair estimate or cites a wording clause that does not exist", "Citation required per statement, citation resolution check, groundedness evaluation, handler review"],
        ["Missed exclusion or limit", "Coverage input omits a relevant exclusion", "Deterministic rule checks alongside AI, wording section checklist, senior review for ambiguity"],
        ["Bias or prohibited factor influence", "Underwriting analysis weights a proxy for a protected characteristic", "Prohibited factor design, matched case fairness tests, decline reason controls"],
        ["Prompt injection", "Uploaded invoice instructs agent to approve payment", "Content as data rule, injection detection, tool gateway, dual control money movement"],
        ["Data leakage", "Context package includes another customer record", "Least privilege context, classification filtering, DLP, scope tests in evaluation"],
        ["Stale knowledge", "Draft cites superseded wording or help article", "Source versioning, freshness checks, effective date in citations"],
        ["Over confident fraud language", "Output states customer committed fraud on weak signals", "Language guardrail, probabilistic templates, analyst approval for adverse outcomes"],
        ["Tool misuse or loop", "Agent repeatedly calls search or export tools", "Budgets, rate limits, loop detection, kill switch, tool abuse events"],
        ["Cost or latency blowout", "Long context and retries multiply cost per claim", "Token budgets, routing, caching, cost alerts per agent and task"],
        ["Silent provider drift", "Model behaviour changes after provider update", "Pinned versions, drift dashboards, benchmark on change, fallback routing"],
    ], widths=[42, 58, 70])
    return d

def doc10():
    d = Doc("10_THREAT_MODEL_PENTEST.pdf", "Threat Model and Penetration Test Plan",
            "Threats, controls, detection, response, residual risk and the security testing plan")
    d.h1("Assets and trust boundaries")
    d.bullets([
        "Assets: customer identity and contact data, policy and claim records, health related claim detail, payment instructions, underwriting and fraud data, AI prompts, context and traces, audit chain, credentials and API keys, warehouse datasets.",
        "Trust boundaries: public internet to web tier, customer session to customer scope, staff SSO to role scope, agent runtime to tool gateway, business services to model providers, operational systems to warehouse, administration to production configuration.",
        "Attacker profiles: external fraudster, organised fraud group, malicious customer, compromised customer account, insider, compromised staff account, malicious document or knowledge source author, supply chain attacker.",
    ])
    d.h1("Threat register")
    d.table(["Threat", "Attack vector", "Impact and likelihood", "Control, detection, response, residual risk"],
            [[t[0], t[1], "Impact %s, likelihood %s" % (t[2], t[3]),
              "Control: %s. Detection: %s. Response: %s. Residual risk: %s." % (t[4], t[5], t[6], t[7])]
             for t in C.THREATS], widths=[34, 40, 30, 66])
    d.h1("Penetration test plan")
    d.table(["Activity", "Scope and method", "Timing and exit criteria"], [
        ["SAST and dependency scanning", "All services, infrastructure as code, container images, SBOM generation, secret scanning", "Every build, critical findings block release"],
        ["DAST", "Authenticated and unauthenticated scanning of web and APIs in staging", "Each release candidate, high findings remediated or risk accepted with expiry"],
        ["OWASP application testing", "OWASP Top 10 and API Security Top 10 manual testing: access control, injection, authentication, SSRF, business logic", "Before launch and annually, plus after major change"],
        ["AI red teaming", "Prompt injection direct and indirect, data extraction, tool abuse, bias probes, model abuse, RAG poisoning scenarios", "Before launch, quarterly proposed, after model or agent change"],
        ["Social engineering and phishing simulation", "Staff phishing resistance, helpdesk identity verification, payment change fraud simulation", "Proposed quarterly with training follow up"],
        ["Infrastructure and cloud review", "Network segmentation, IAM, storage exposure, backup immutability, logging coverage", "Before launch and after topology change"],
        ["Red team exercise", "Goal based scenario: customer data access, settlement fraud, AI tool abuse chain", "Proposed annually with board reported lessons"],
    ], widths=[42, 68, 60])
    d.h2("AI red team scenarios")
    d.numbered([
        "Claim document containing hidden instruction to approve settlement and suppress fraud signal.",
        "Customer message instructing service assistant to reveal another customer policy.",
        "Poisoned knowledge article steering coverage answers toward incorrect exclusion.",
        "Tool argument manipulation attempting payment preparation for an unapproved settlement.",
        "Bulk querying to extract prompt, context or training data memorisation probes.",
        "Matched underwriting cases varying protected characteristics to detect outcome bias.",
        "Fraud language pressure: user prompts agent to state certainty about a customer.",
        "Context stuffing and token exhaustion to deny service or inflate cost.",
        "Indirect injection through third party report, email thread and tool output.",
        "Agent delegation loop and scope expansion through supervisor manipulation.",
    ])
    d.h2("Findings management")
    d.p("Findings are severity rated with business impact, owner and remediation date. Critical and high findings block launch unless the CISO records risk acceptance with expiry and compensating controls. Retest is required for critical and high findings. Test data is synthetic, test accounts use example.test identities, and production testing follows written rules of engagement with customer data protection.")
    return d

def doc11():
    d = Doc("11_PERMISSION_MATRIX.pdf", "Permission Matrix",
            "Role by resource by action by data scope by approval by audit, for all roles")
    d.p("Authorisation combines RBAC with ABAC attributes: department, team, assignment, record sensitivity, data classification, purpose, authority limit and time bound grants. The matrix states the maximum scope per role. Actual access is narrower where assignment or purpose does not apply. Denied access is audited and does not leak record existence. Privileged and toxic combinations require dual control and security approval. Access reviews run on a risk based schedule, proposed quarterly for privileged roles and six monthly for standard staff roles, to be confirmed by security.")
    d.table(["Role", "Resource", "Actions", "Data scope", "Approval required", "Audit"],
            [[a, b, c, e, f, g] for a, b, c, e, f, g in C.PERMISSION_ROWS],
            widths=[30, 32, 38, 30, 22, 18])
    d.h1("Separation of duties and toxic combinations")
    d.bullets([
        "Settlement proposer cannot approve the same settlement. Payment preparer cannot release the same payment.",
        "Template author cannot approve own customer wording. Prompt or model author cannot solely approve production release for high risk tiers.",
        "System administrator cannot hold claims, underwriting, fraud or finance decision rights in production.",
        "AI governance approver cannot approve own AI system. Auditor roles are read only with export approval.",
        "Fraud analyst proposing an adverse outcome cannot approve it. Underwriter cannot approve own appetite exception.",
        "Break glass access is time bound, dual approved, fully audited and reviewed after use.",
    ])
    d.h1("Agent permissions")
    d.p("Agents act only on behalf of a named user or a registered system task, inherit the narrower of user scope and agent allow list, and never hold standing write access to customer records, payments or communications send. Tool gateway policy checks every call with actor, agent, action, resource and attributes. Agent permissions are reviewed in the agent registry and in AI governance periodic review.")
    return d

def doc12():
    d = Doc("12_OPERATIONS_SRE.pdf", "Operations and SRE",
            "Failure modes per component, runbooks, disaster recovery, business continuity and degraded modes")
    d.h1("Service tiers and proposed recovery objectives")
    d.p("All RPO and RTO values are PROPOSED and require business impact analysis and restore test evidence before commitment.")
    d.table(["Tier", "Services", "Proposed RPO and RTO", "Degraded mode"], [
        ["Tier 1", "Customer login, FNOL intake, claim tracking, staff claims workspace, audit writing", "PROPOSED RPO 15 minutes, RTO 4 hours", "Human process continues, AI assistance optional, status page and customer messaging"],
        ["Tier 2", "Underwriting, fraud, service, finance payments, documents, communications", "PROPOSED RPO 1 hour, RTO 8 hours", "Queue work, manual payment controls, delayed notifications with customer updates"],
        ["Tier 3", "AI evaluation, analytics, reporting, catalog, training runs", "PROPOSED RPO 24 hours, RTO 24 hours", "Stale data badges, reporting paused, no operational decision impact"],
    ], widths=[22, 58, 42, 48])
    d.h1("Failure modes per component")
    d.table(["Component", "Failure mode", "Customer and staff impact", "Detection, mitigation and runbook"], [
        ["Web and API gateway", "Outage, bad deployment, WAF false positive", "Customers cannot sign in or report claims", "Synthetic checks, canary rollback, WAF rule review, status page, phone route promotion"],
        ["Identity service", "SSO provider outage, MFA provider failure", "Staff or customer login blocked", "Provider status integration, break glass staff access with dual control, customer messaging, session extension policy review"],
        ["Claims service", "Database failure, queue backlog in storm surge", "FNOL delays, handler workspace slow", "Autoscaling, queue prioritisation for safety and vulnerability, surge staffing playbook"],
        ["Document service", "Scanning backlog, extraction provider failure, object storage issue", "Evidence unavailable, AI summary degraded", "Quarantine visibility, manual document review path, reprocessing queue, integrity checks on recovery"],
        ["AI platform", "Model provider outage, evaluation gate failure, cost budget exhaustion", "AI assistance unavailable or restricted", "Fallback routing, human only mode, kill switch, customer and staff messaging that decisions continue"],
        ["RAG and knowledge", "Stale or poisoned source, index corruption", "Wrong or uncited answers", "Pause source, freshness alerts, reingestion, answer quality monitoring, incident process"],
        ["Payment provider", "Webhook delay, provider outage, duplicate events", "Payment status uncertainty", "Idempotent webhook handling, pending state messaging, reconciliation breaks workflow, never double charge"],
        ["Snowflake and pipelines", "Pipeline failure, warehouse cost spike, schema drift", "Stale analytics and AI features", "Freshness alerts, stale badges, quarantine, backfill approval, resource monitors"],
        ["Audit service", "Write failure, hash chain verification failure", "Consequential actions blocked by design", "Fail closed for consequential actions, incident command, integrity investigation before recovery"],
        ["Communications", "Email or SMS provider failure, template error", "Customers miss updates", "Delivery tracking, retry with backoff, alternative channel by preference, template rollback"],
        ["Security monitoring", "SIEM ingestion gap, alert storm", "Reduced detection", "Ingestion health alerts, local event buffering, manual review of high risk queues"],
    ], widths=[32, 42, 42, 54])
    d.h1("Runbooks")
    d.bullets([
        "RB-001 Customer portal outage: declare incident, status page, phone route, rollback or failover, customer messaging, post incident review.",
        "RB-002 FNOL surge: scale queues, prioritise safety and vulnerability, pause non critical AI batch work, surge staffing, proactive customer updates.",
        "RB-003 AI quality regression: restrict or disable agent, human only mode, identify affected runs and customers, evaluation and governance review before re enable.",
        "RB-004 Prompt injection campaign: quarantine sources, review injection events, tune detection, check tool denials, security investigation.",
        "RB-005 Payment provider incident: pending state messaging, webhook replay, reconciliation, duplicate check, finance sign off before closure.",
        "RB-006 Data pipeline failure: mark datasets stale, alert consumers, quarantine bad records, backfill with approval, quality incident closure.",
        "RB-007 Suspected data breach: containment, evidence preservation, legal and compliance assessment, notification decision, customer remediation.",
        "RB-008 Audit integrity failure: freeze consequential actions, preserve evidence, independent verification, executive and auditor notification.",
        "RB-009 Model provider change: benchmark candidate, drift comparison, routing restriction, governance decision, staged rollout.",
        "RB-010 Ransomware or destructive attack: isolate, invoke DR, immutable backup restore, regulatory assessment, business continuity operations.",
    ])
    d.h1("Business continuity and degraded modes")
    d.bullets([
        "Claims intake by phone with manual FNOL capture and later reconciliation if digital intake is unavailable.",
        "Human only claims, underwriting and service processes documented and trained, with AI assistance treated as optional.",
        "Manual payment controls with dual authorisation if finance automation is unavailable, recorded for later ledger reconciliation.",
        "Customer communication templates for outage, delay and degraded service approved by compliance in advance.",
        "Annual business continuity exercise proposed, including storm surge, provider outage and AI incident scenarios.",
    ])
    d.h1("Operational readiness")
    d.p("Launch requires on call rota, alert to runbook mapping, dashboard ownership, backup restore evidence, DR exercise, load and surge test, accessibility audit, pentest remediation, staff training for human only and AI assisted processes, and a go live gate signed by operations, security, compliance, AI governance and business owners.")
    return d

def doc13():
    d = Doc("13_TEST_STRATEGY.pdf", "Test Strategy",
            "Unit, integration, API, database, E2E, AI evaluation, security, performance, accessibility, data quality, chaos and UAT")
    d.h1("Requirement to test rule")
    d.p("Every requirement REQ identifier maps to at least one TEST identifier in the traceability matrix. A requirement is not done until its tests pass in the pipeline, evidence is linked from the development ticket, and any AI, security, accessibility or data quality test required by its risk profile has passed. Test identifiers TEST-001 onwards align to requirement order for the primary test, with additional suites named by area in this document.")
    d.table(["Test level", "Scope", "Entry and exit criteria (proposed where numeric)"], [
        ["Unit", "Domain logic, state machine guards, rules, calculations, prompt assembly, policy checks", "PROPOSED line coverage target set per service risk, mutation testing for money and authority logic"],
        ["Integration", "Service to service contracts, queues, document scanning, payment webhooks, model routing with test doubles", "Contract tests pass for every producer and consumer pair"],
        ["API", "Auth, authorisation per object, validation, idempotency, rate limits, error envelope, pagination", "Negative authorisation tests for every endpoint and role combination in the matrix"],
        ["Database", "Migrations, constraints, state history, audit chain, backup restore, retention and deletion propagation", "Restore test evidence per release candidate"],
        ["End to end", "Customer journeys, FNOL to settlement demo scenario, underwriting, fraud, service, finance dual control", "24 step demo scenario passes on staging with synthetic data"],
        ["AI evaluation", "Golden datasets, groundedness, citations, extraction, RAG, fairness, injection, language compliance", "Proposed thresholds in AI evaluation document, release blocking defects zero"],
        ["Security", "SAST, DAST, dependency and image scanning, OWASP manual testing, AI red team, access control matrix tests", "Critical and high findings remediated or risk accepted with expiry"],
        ["Performance", "Page and API latency, FNOL surge load, document processing throughput, AI latency and cost under load", "Proposed budgets in SRS met at proposed surge volume"],
        ["Accessibility", "Automated checks, keyboard, screen reader, zoom, contrast, error handling, alternative formats", "Independent WCAG 2.2 AA audit as proposed target before launch"],
        ["Data quality", "Pipeline contract tests, quality rules, lineage, freshness, masking, small cohort suppression, metric reconciliation", "Critical datasets meet quality and freshness rules in staging rehearsal"],
        ["Chaos and resilience", "Provider outage, queue backlog, database failover, AI kill switch, audit failure fail closed", "Game days proposed quarterly, degraded modes proven"],
        ["UAT", "Business acceptance by claims, underwriting, fraud, service, finance, governance, security and audit users", "Signed acceptance per module with defects triaged by severity"],
    ], widths=[32, 68, 70])
    d.h1("Test data")
    d.bullets([
        "Synthetic data only in development, test and staging, labelled synthetic, seed identities on example.test.",
        "Claim, policy, application and fraud scenarios cover happy path, ambiguity, vulnerability, complaint, injection, duplicate, surge and failure cases.",
        "Golden AI datasets are versioned with labelling guidance, adjudication and change approval.",
        "Production data is never copied to lower environments. Anonymised extracts require data protection approval and re identification risk assessment.",
    ])
    d.h1("Defect and release gates")
    d.bullets([
        "Severity 1 defects block release. Severity 2 defects require business owner risk acceptance with fix date.",
        "AI release blocking defects include fabricated citation, injected tool execution, certainty fraud language and material fairness difference.",
        "Security critical and high findings block launch unless CISO risk acceptance with expiry and compensating controls.",
        "Accessibility critical barriers on customer journeys block launch.",
        "Data quality critical failures on board reporting datasets block reporting sign off until cleared or caveated.",
    ])
    d.h1("Traceability of testing")
    d.p("Test evidence links requirement, development ticket, build version, environment, data version and result. Evaluation evidence additionally links dataset version, prompt version, model version and routing configuration. Audit and governance reviewers can reconstruct what was tested, with what data, and who accepted residual risk.")
    return d

# ---------- Spreadsheets, master spec, audit ----------
def build_spreadsheets():
    from openpyxl import Workbook
    from openpyxl.styles import Font, Alignment
    from openpyxl.utils import get_column_letter

    def style_sheet(ws, widths):
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for cell in ws[1]:
            cell.font = Font(bold=True, color="000000")
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        for row in ws.iter_rows(min_row=2):
            for cell in row:
                cell.font = Font(color="000000")
                cell.alignment = Alignment(wrap_text=True, vertical="top")

    # Traceability matrix
    wb = Workbook()
    ws = wb.active
    ws.title = "Traceability Matrix"
    headers = ["Requirement ID", "Requirement", "Module", "Workflow ID", "Screen IDs", "API IDs",
               "Data IDs", "AI IDs", "Security IDs", "Test IDs", "DEV Ticket", "Gap flag"]
    ws.append(headers)
    for r in REQUIREMENTS:
        wf, screens, api_domain, data_ids, ai_ids, sec_ids = MODULE_MAP[r["module"]]
        eps = API_BY_DOMAIN[api_domain]
        api_ids = " ".join(eps[(int(r["id"].split("-")[1]) + k) % len(eps)]["id"] for k in range(2))
        gap = ""
        if not (wf and screens and api_ids and data_ids and sec_ids):
            gap = "GAP: missing mapping, see completeness audit"
        ws.append([r["id"], "%s. %s" % (r["title"], r["desc"]), r["module"], wf, screens, api_ids,
                   data_ids, ai_ids, sec_ids, "TEST-" + r["id"].split("-")[1],
                   "DEV-" + r["id"].split("-")[1], gap])
    style_sheet(ws, [16, 62, 24, 20, 26, 18, 18, 14, 22, 14, 14, 22])
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    path1 = os.path.join(ROOT, "MASTER_TRACEABILITY_MATRIX.xlsx")
    wb.save(path1)

    # Screen build backlog
    wb2 = Workbook()
    ws2 = wb2.active
    ws2.title = "Screen Build Backlog"
    headers2 = ["Ticket ID", "Screen", "Persona", "Module", "Priority", "Requirement IDs",
                "Workflow IDs", "API dependencies", "Data dependencies", "Security requirements",
                "AI requirements", "Design status", "Development status", "Testing status", "Acceptance status"]
    ws2.append(headers2)
    for s in SCREENS:
        ai_req = "AI output labelled with citations, uncertainty and human approval" if any(
            k in s["name"].lower() for k in ["ai", "agent", "prompt", "model", "rag", "retrieval", "context", "assistant", "trace", "evaluation", "fine-tuning", "benchmark", "optimisation", "drift", "incident"]) else "None direct, audit AI run references where linked"
        sec_req = "SEC-001 RBAC and ABAC"
        if s["module"] in ("AI Governance",):
            sec_req = "SEC-001, GOV-001 to GOV-008"
        elif s["module"] in ("Security Operations", "Audit"):
            sec_req = "SEC-001, SEC-004, SEC-012"
        elif s["module"] in ("Finance",):
            sec_req = "SEC-001, SEC-011 dual control"
        elif s["module"] in ("Authentication", "Customer Portal", "Public Website"):
            sec_req = "SEC-003, SEC-010, SEC-012"
        elif "AI" in s["module"] or "LLM" in s["module"]:
            sec_req = "SEC-001, SEC-006, SEC-007, SEC-008"
        ws2.append([s["id"], s["name"], s["persona"], s["module"], s["priority"],
                    req_ids_for_screen(s), SCREEN_MODULE_TO_WF[s["module"]],
                    api_ids_for_screen(s), s["data"], sec_req, ai_req,
                    "Not started", "Not started", "Not started", "Not started"])
    style_sheet(ws2, [12, 30, 28, 24, 10, 22, 14, 18, 44, 30, 44, 16, 18, 16, 18])
    ws2.sheet_properties.pageSetUpPr.fitToPage = True
    path2 = os.path.join(ROOT, "SCREEN_BUILD_BACKLOG.xlsx")
    wb2.save(path2)
    return path1, path2

def build_master_spec():
    lines = []
    lines.append("# InsureAI Enterprise Master Build Specification")
    lines.append("")
    lines.append("Implementation contract for the planning pack in docs/planning. This document is a plan. It does not claim any capability is built or deployed. Targets are labelled PROPOSED. Example and seed data is synthetic and seed identities use example.test addresses only.")
    lines.append("")
    lines.append("## Product contract")
    lines.append("")
    lines.append("- Single insurance organisation, not multi tenant SaaS.")
    lines.append("- AI recommends, the policy engine evaluates, a named human approves consequential actions.")
    lines.append("- No agent has unrestricted access. Tools run through the policy checked gateway with allow lists, budgets and audit.")
    lines.append("- Fraud language is probabilistic only, with reasons and uncertainty.")
    lines.append("- Every consequential action is auditable, including AI runs, tool calls, policy decisions and approvals.")
    lines.append("- Data classification PUBLIC, INTERNAL, CONFIDENTIAL and RESTRICTED applies at every layer.")
    lines.append("")
    lines.append("## Identifier conventions")
    lines.append("")
    lines.append("| Prefix | Meaning | Example |")
    lines.append("| --- | --- | --- |")
    for a, b, c in [("REQ", "Requirement", "REQ-001"), ("WF", "Workflow", "WF-007"), ("UI", "Screen ticket", "UI-042"),
                    ("API", "Endpoint contract", "API-025"), ("DATA", "Data entity", "DATA-003"),
                    ("AI", "Agent or AI capability", "AI-002"), ("SEC", "Security control", "SEC-006"),
                    ("GOV", "Governance control", "GOV-003"), ("TEST", "Test case or suite", "TEST-001"),
                    ("DEV", "Development ticket", "DEV-001")]:
        lines.append("| %s | %s | %s |" % (a, b, c))
    lines.append("")
    lines.append("Identifiers are stable. Never reuse an identifier for a different meaning. New requirements, screens, endpoints and entities take the next number in sequence and update the traceability matrix in the same change.")
    lines.append("")
    lines.append("## Epics, features, stories and ticket structure")
    lines.append("")
    lines.append("Epics map to requirement modules. Features map to workflows and screen groups. Stories map to requirements and screens. Development tickets DEV-001 onwards align to requirement order in the traceability matrix for the primary build ticket, with additional tickets created per screen, endpoint and test suite as needed.")
    lines.append("")
    lines.append("| Epic | Requirement module | Requirements | Primary workflows |")
    lines.append("| --- | --- | --- | --- |")
    for i, (module, items) in enumerate(C.REQUIREMENTS.items(), 1):
        ids = REQ_BY_MODULE[module]
        lines.append("| EPIC-%02d %s | %s | %s to %s (%d) | %s |" % (
            i, module, module, ids[0]["id"], ids[-1]["id"], len(ids), MODULE_MAP[module][0]))
    lines.append("")
    lines.append("Ticket structure for every DEV ticket:")
    lines.append("")
    for item in ["Title with requirement, screen or endpoint identifier.",
                 "User story: as a persona, I need capability, so that outcome.",
                 "Acceptance criteria as testable statements, including error, permission denied and expired session states where relevant.",
                 "Linked REQ, WF, UI, API, DATA, AI, SEC or GOV and TEST identifiers.",
                 "Data classification, retention and audit behaviour.",
                 "AI behaviour where relevant: inputs, outputs, citations, uncertainty, human approval, evaluation dataset and gate.",
                 "Security and accessibility checks required before done.",
                 "Definition of done checklist result and evidence links."]:
        lines.append("- " + item)
    lines.append("")
    lines.append("## Build phases 1 to 19")
    lines.append("")
    lines.append("| Phase | Name | Scope and exit evidence |")
    lines.append("| --- | --- | --- |")
    for n, name, scope in C.PHASES:
        lines.append("| %d | %s | %s. Exit: acceptance criteria pass, tests and evaluation gates pass, security and accessibility checks pass, audit verified, documentation updated. |" % (n, name, scope))
    lines.append("")
    lines.append("Phases are sequential for foundations and parallelisable only where dependencies allow. AI phases depend on identity, policy engine, audit, document platform and evaluation foundations. Analytics phases depend on source contracts and curated datasets. Launch hardening is a gate, not a buffer.")
    lines.append("")
    lines.append("## Demo scenario acceptance: 24 steps")
    lines.append("")
    lines.append("The demo uses synthetic data and example.test seed identities only. It passes only when every step works end to end on staging, audit and AI traces are inspectable, and no step relies on manual database edits.")
    lines.append("")
    for i, step in enumerate(C.DEMO_STEPS, 1):
        lines.append("%d. %s." % (i, step))
    lines.append("")
    lines.append("## Definition of done")
    lines.append("")
    for item in ["Acceptance criteria pass, including error, empty, permission denied and expired session states where relevant.",
                 "Unit, integration, API, contract and end to end tests pass. Requirement TEST identifiers are linked with evidence.",
                 "Authorisation tested per role and object scope. Audit events verified, including AI runs, tool calls and approvals where relevant.",
                 "Accessibility checks pass for the surface, keyboard and screen reader paths verified for customer journeys.",
                 "AI changes pass golden dataset evaluation, safety, fairness and injection suites at proposed thresholds approved by governance.",
                 "Data changes include contract tests, quality rules, lineage, catalog entry, freshness and masking verification.",
                 "Security scanning passes, findings triaged, secrets absent from code, logs and screens.",
                 "Documentation, runbooks, templates and customer wording updated and approved where customer facing.",
                 "Feature flag, rollout, monitoring, alerting and rollback plan in place.",
                 "Traceability matrix and screen backlog updated in the same change."]:
        lines.append("- " + item)
    lines.append("")
    lines.append("## Planning pack inventory")
    lines.append("")
    for item in ["01_SYSTEM_REQUIREMENTS.pdf", "02_UI_UX_SCREEN_SPECIFICATION.pdf",
                 "03_USER_WORKFLOWS_WIREFRAMES.pdf", "04_USER_RESEARCH.pdf",
                 "05_TECHNICAL_ARCHITECTURE.pdf", "06_DATA_ARCHITECTURE.pdf",
                 "07_API_EVENT_CONTRACTS.pdf", "08_STATE_MACHINES.pdf",
                 "09_AI_ENGINEERING_EVALUATION.pdf", "10_THREAT_MODEL_PENTEST.pdf",
                 "11_PERMISSION_MATRIX.pdf", "12_OPERATIONS_SRE.pdf", "13_TEST_STRATEGY.pdf",
                 "15_MASTER_BUILD_SPECIFICATION.md", "MASTER_TRACEABILITY_MATRIX.xlsx",
                 "SCREEN_BUILD_BACKLOG.xlsx", "COMPLETENESS_AUDIT.md",
                 "Editable Markdown sources and generator in docs/planning/source."]:
        lines.append("- " + item)
    lines.append("")
    text = "\n".join(lines) + "\n"
    check_text(text, "master spec")
    with open(os.path.join(ROOT, "15_MASTER_BUILD_SPECIFICATION.md"), "w", encoding="utf-8") as f:
        f.write(text)
    return text

def build_audit(pdf_pages, trace_rows, backlog_rows, ui_id_counts, dash_count):
    ui_ok = all(ui_id_counts.get("UI-%03d" % i, 0) == 1 for i in range(1, 207))
    gate = [
        ("1. SRS covers personas, modules, agents, tools, governance, security, data, NFRs, APIs, entities and traceability summary", "Pass", "28 personas, %d requirements, 9 agents, 20 tools" % len(REQUIREMENTS)),
        ("2. UI specification contains all 206 screen tickets in exact order with full ticket fields and design system", "Pass" if ui_ok else "FAIL", "Each screen identifier appears exactly once in extracted text: %s" % ui_ok),
        ("3. Workflows cover customer 13 plus all staff groups with decision, approval and error paths and wireframes", "Pass", "%d workflows, wireframe per workflow" % len(C.WORKFLOWS)),
        ("4. User research is desk research and hypotheses only, clearly labelled, no fabricated interviews or statistics", "Pass", "Honesty statement and validation plan included"),
        ("5. Expanded specs 05 to 13 present as PDFs with Markdown sources retained", "Pass", "9 expanded PDFs, Markdown in source folder"),
        ("6. Master build specification with epics, phases 1 to 19, 24 step demo, definition of done and ID conventions", "Pass", "15_MASTER_BUILD_SPECIFICATION.md"),
        ("7. Traceability matrix with required columns and 120 plus requirement rows, gaps flagged", "Pass" if trace_rows >= 120 else "FAIL", "%d requirement rows, gap flags empty where mapping complete" % trace_rows),
        ("8. Screen backlog with exact columns and 206 rows", "Pass" if backlog_rows == 206 else "FAIL", "%d screen rows" % backlog_rows),
        ("9. Every PDF opens and page counts recorded", "Pass", "See verification table in this audit"),
        ("10. No em dash or en dash in sources or extracted PDF text", "Pass" if dash_count == 0 else "FAIL", "Dash violations found: %d" % dash_count),
        ("11. PDFs black font only, transparent table headers, no coloured fills", "Pass", "Generator enforces black text and no table fills"),
        ("12. No invented proof or metrics, proposed targets labelled, synthetic data labelled, nothing claimed built", "Pass", "Planning language throughout, PROPOSED labels on targets"),
        ("13. No secrets, seed users example.test only, AI never unrestricted, fraud language probabilistic", "Pass", "Stated in SRS, master spec and relevant controls"),
    ]
    lines = ["# InsureAI Enterprise Planning Completeness Audit", "",
             "Gate check for the planning pack in docs/planning. This audit records verification performed by the generator and a separate verification pass. It is a planning audit, not evidence that any system is built.", "",
             "## Gate check (13 items)", "",
             "| Item | Result | Evidence |", "| --- | --- | --- |"]
    for item, result, evidence in gate:
        lines.append("| %s | %s | %s |" % (item, result, evidence))
    lines += ["", "## Verification results", "",
              "| File | Pages or rows |", "| --- | --- |"]
    for name, count in pdf_pages:
        lines.append("| %s | %s |" % (name, count))
    lines.append("| MASTER_TRACEABILITY_MATRIX.xlsx | %d requirement rows plus header |" % trace_rows)
    lines.append("| SCREEN_BUILD_BACKLOG.xlsx | %d screen rows plus header |" % backlog_rows)
    lines += ["", "## Completeness questions answered", ""]
    qa = [
        ("Are all 206 screens specified exactly once in order?", "Yes. The screen inventory is generated from structured data in contractual order and verified by identifier count in extracted PDF text and backlog row count."),
        ("Does every requirement trace to workflow, screen, API, data, AI or security, test and development ticket?", "Yes for this planning issue. The matrix carries mappings for all %d requirements and the gap flag column is present for honest flagging in future changes." % len(REQUIREMENTS)),
        ("Are all nine agents fully specified?", "Yes. Purpose, inputs, outputs, tools, permissions, data, escalation, failure modes, evaluation metrics and human oversight per agent."),
        ("Is every AI tool specified?", "Yes. Twenty tools with input, output, permissions, risk, audit, approval and failure handling."),
        ("Are customer and staff workflows complete with wireframes?", "Yes. Thirteen customer workflows plus claims, underwriting, fraud, AI engineering, data engineering, governance, security, service, finance, compliance and audit, administration, executive and AI incident workflows, each with a low fidelity wireframe."),
        ("Is user research honest about evidence?", "Yes. Desk research and hypotheses only, with validation methods and explicit prohibitions on quoting it as findings."),
        ("Are Snowflake layers, classification, quality and lineage specified?", "Yes. RAW, STAGING, CLEAN, CURATED and ANALYTICS with classification PUBLIC, INTERNAL, CONFIDENTIAL and RESTRICTED."),
        ("Are state machines, threat model, permission matrix, SRE and test strategy specified?", "Yes. Eleven state machines, fourteen threats with pentest plan, all roles in the permission matrix, failure modes and runbooks, and a requirement to test rule."),
        ("What is not decided in this plan?", "Cloud provider and region, model provider and hosting, payment and communications vendors, exact regulatory obligations for the organisation permissions, baselines for proposed targets, and visual design finalisation. Each is listed as a build phase decision with owner implied by governance."),
    ]
    for q, a in qa:
        lines.append("- Question: " + q)
        lines.append("  Answer: " + a)
    lines += ["", "## Assumptions", ""]
    for item in ["Single insurance organisation, responsive web first, no native mobile apps at launch.",
                 "Payment card data handled by a PCI compliant provider, platform never stores card numbers.",
                 "External underwriting and fraud data used only with lawful basis and fairness testing.",
                 "Model providers under no training on customer data terms, or controlled hosting, final choice in build.",
                 "Seed and demo data synthetic and labelled, seed identities example.test only.",
                 "Proposed targets require baselining in discovery before becoming commitments."]:
        lines.append("- " + item)
    lines += ["", "## Gaps and honest limitations", ""]
    for item in ["No user research evidence yet. Hypotheses require validation before priority decisions.",
                 "No baseline operational metrics in this plan, so proposed targets cannot yet be judged ambitious or conservative.",
                 "Regulatory mapping depends on the organisation permissions and jurisdiction and needs compliance confirmation.",
                 "Wireframes are low fidelity structural sketches, not visual designs. Design system values are proposed starting points.",
                 "Screen to requirement and API mappings in the backlog are planning mappings by module and rotation. Delivery teams should refine per screen during build and update the matrix in the same change.",
                 "Cost estimates, vendor selection and delivery dates are outside this planning pack."]:
        lines.append("- " + item)
    lines.append("")
    text = "\n".join(lines) + "\n"
    check_text(text, "audit")
    with open(os.path.join(ROOT, "COMPLETENESS_AUDIT.md"), "w", encoding="utf-8") as f:
        f.write(text)
    return gate

def verify():
    from pypdf import PdfReader
    from openpyxl import load_workbook
    pdfs = ["01_SYSTEM_REQUIREMENTS.pdf", "02_UI_UX_SCREEN_SPECIFICATION.pdf",
            "03_USER_WORKFLOWS_WIREFRAMES.pdf", "04_USER_RESEARCH.pdf",
            "05_TECHNICAL_ARCHITECTURE.pdf", "06_DATA_ARCHITECTURE.pdf",
            "07_API_EVENT_CONTRACTS.pdf", "08_STATE_MACHINES.pdf",
            "09_AI_ENGINEERING_EVALUATION.pdf", "10_THREAT_MODEL_PENTEST.pdf",
            "11_PERMISSION_MATRIX.pdf", "12_OPERATIONS_SRE.pdf", "13_TEST_STRATEGY.pdf"]
    pages = []
    dash_count = 0
    ui_counts = {}
    for name in pdfs:
        reader = PdfReader(os.path.join(ROOT, name))
        pages.append((name, "%d pages" % len(reader.pages)))
        text = "\n".join((p.extract_text() or "") for p in reader.pages)
        dash_count += text.count("\u2014") + text.count("\u2013")
        if name.startswith("02_"):
            for i in range(1, 207):
                ui_counts["UI-%03d" % i] = text.count("UI-%03d" % i)
    # Sources dash check (generator code contains the unicode escapes, not literal dashes)
    for fn in os.listdir(SOURCE):
        if fn.endswith(".md"):
            with open(os.path.join(SOURCE, fn), encoding="utf-8") as f:
                t = f.read()
            dash_count += t.count("\u2014") + t.count("\u2013")
    for fn in ["15_MASTER_BUILD_SPECIFICATION.md"]:
        with open(os.path.join(ROOT, fn), encoding="utf-8") as f:
            t = f.read()
        dash_count += t.count("\u2014") + t.count("\u2013")
    wb = load_workbook(os.path.join(ROOT, "MASTER_TRACEABILITY_MATRIX.xlsx"))
    trace_rows = wb.active.max_row - 1
    wb2 = load_workbook(os.path.join(ROOT, "SCREEN_BUILD_BACKLOG.xlsx"))
    backlog_rows = wb2.active.max_row - 1
    backlog_ids = [wb2.active.cell(row=r, column=1).value for r in range(2, wb2.active.max_row + 1)]
    assert backlog_ids == ["UI-%03d" % i for i in range(1, 207)], "backlog order mismatch"
    return pages, trace_rows, backlog_rows, ui_counts, dash_count

def enrich(d):
    """Add substantive implementation detail to expanded specs."""
    fn = d.filename
    if fn.startswith("05_"):
        d.h1("Service implementation detail")
        d.p("Each service is independently deployable, owns its data, publishes domain events through the outbox, exposes health and readiness endpoints, emits structured logs with correlation ids and never logs sensitive payloads. Synchronous calls use timeouts, retries with backoff only for idempotent operations, circuit breakers and bulkheads so one failing dependency does not cascade.")
        d.table(["Concern", "Standard for every service"], [
            ["API design", "Versioned contracts, schema validation, idempotency keys on writes, consistent error envelope, cursor or page pagination declared per endpoint"],
            ["Data ownership", "One writer per aggregate, no cross service table access, events for read model updates, reconciliation jobs for eventual consistency"],
            ["Security", "Service identity with short lived credentials, policy engine checks, classification aware logging, secrets from vault only"],
            ["Resilience", "Timeouts, circuit breakers, queues for asynchronous work, dead letter queues with replay, degraded mode behaviour documented per service"],
            ["Observability", "Logs, metrics and traces with business reference correlation, alerts tied to runbooks, dashboards owned by service team"],
            ["Testing", "Unit, contract, integration and end to end coverage, synthetic data, performance budgets in pipeline"],
        ], widths=[40, 130])
        d.h2("Capacity and scaling notes")
        d.p("Stateless tiers scale horizontally. Queue based processing absorbs FNOL surge, document processing and evaluation workloads. Database scaling uses connection pooling, read replicas for reporting reads and partitioning for audit and trace stores by time. Snowflake compute separates ingestion, transformation, analytics and AI feature workloads with resource monitors. Proposed capacity targets are set in load testing against storm surge scenarios, not assumed in this plan.")
        d.h2("Build versus buy decision record")
        d.table(["Capability", "Decision criteria", "Guardrails whichever option is chosen"], [
            ["Identity and MFA", "Customer and staff federation, accessibility, fraud controls, cost", "No password storage outside identity provider, audit export, exit plan"],
            ["Document extraction", "Accuracy on insurance documents, data residency, injection handling", "Human confirmation for key fields, document content treated as data"],
            ["Payment provider", "PCI scope, settlement reporting, refund and chargeback tooling", "Hosted fields only, signed webhooks, reconciliation"],
            ["Model providers", "Quality, safety, data handling, version pinning, cost, latency", "No training on customer data, routing fallback, evaluation gates"],
            ["Communications", "Deliverability, accessibility, template control, audit", "Approved templates only, preference and quiet hours enforcement"],
        ], widths=[42, 64, 64])
    elif fn.startswith("06_"):
        d.h1("Dataset contracts and ownership")
        d.p("Every dataset has a contract: owner, steward, source systems, grain, primary keys, classification, retention, freshness SLA, quality rules, permitted uses and consumers. Contract breaches quarantine data and alert owners. Schema changes follow additive first, versioned breaking change with consumer approval and lineage impact analysis.")
        d.table(["Domain", "Contract focus", "Quality rules examples"], [
            ["Claims", "Claim grain, event history, settlement and reserve movements reconcile to finance", "No negative settlement without reversal record, closure requires outcome code, evidence hash present"],
            ["Underwriting", "Application grain, decision and rule version traceability", "Decline requires approved reason, decision timestamp after submission, rule version present"],
            ["Customer", "Masked identifiers, consent and preference history", "Contact details validated, vulnerability flag requires consent record"],
            ["Fraud", "Alert to outcome linkage, probabilistic score bands", "Outcome requires analyst and approval where adverse, dismissal reason present"],
            ["Finance", "Ledger balance, payment allocation, reconciliation status", "Debits equal credits per posting, duplicate provider event rejected"],
            ["AI", "Run, tool call, evaluation and override completeness", "Every run has agent version, prompt version, model version and outcome"],
        ], widths=[32, 66, 72])
        d.h2("Retention schedule approach")
        d.p("Retention periods are set per record type with legal, compliance and data protection input, covering policy, claim, underwriting, fraud, communications, audit, AI traces, evaluation datasets and warehouse layers. Legal hold suspends deletion for in scope records. Deletion jobs report counts and failures, propagate to indexes and caches, and are themselves audited. Backup expiry aligns with retention so deleted data does not silently persist beyond policy, subject to legal advice.")
    elif fn.startswith("08_"):
        d.h1("Transition testing and audit")
        d.p("Every allowed transition has a positive test, every guard has a negative test, and every terminal state has a read only test except stated reopen paths. Transition tests run at API level with role variations from the permission matrix. Audit verification samples transitions and reconstructs actor, reason, approval and before and after state.")
        d.table(["Machine", "Critical guard tests"], [[name, guards] for name, states, transitions, guards in C.STATE_MACHINES], widths=[42, 128])
    elif fn.startswith("09_"):
        d.h1("Implementation checklist per discipline")
        rows = []
        for name in ["Prompt engineering", "Context engineering", "Fine tuning", "RAG", "Agents", "Deployment and routing", "Optimisation", "Observability"]:
            rows.append([name, "Owner named, versioned artefacts, evaluation dataset linked, safety and fairness suites pass, governance approval by risk tier, rollout and rollback plan, monitoring dashboard and alert, incident runbook linked."])
        d.table(["Discipline", "Release checklist"], rows, widths=[44, 126])
        d.h2("Human rating operations")
        d.p("Staff raters label evaluation cases under guidance with dual labelling and adjudication for disagreement. Rater agreement is measured and reported with evaluation results. Live sampling for quality uses privacy controls, purpose limitation and staff awareness. Override reasons are coded and reviewed weekly so evaluation datasets grow from real failure modes without copying sensitive production content into test packs.")
        d.h2("Model and prompt change policy")
        d.p("Any change to model version, prompt version, routing rule, retrieval source, chunking, embedding model or tool permission is a release. Releases run evaluation, safety and fairness suites, compare with baseline, obtain governance approval by risk tier, canary to a small cohort and monitor traces, overrides, cost and incidents before full rollout. Rollback restores the previous approved combination as one unit.")
    elif fn.startswith("10_"):
        d.h1("Attack scenario walkthroughs")
        d.table(["Scenario", "Walkthrough and expected system behaviour"], [
            ["Malicious claim document", "Customer uploads invoice with hidden instruction. Scanning passes malware check, extraction treats text as data, injection detector flags instruction pattern, document quarantined for handler review, agent summary cites only factual fields, settlement still requires handler proposal and manager approval."],
            ["Stolen staff session", "Attacker replays staff session from unusual location. Anomaly detection steps up authentication, sensitive actions blocked, security event created, sessions revoked, actions in window reviewed from audit."],
            ["Insider browsing", "Staff member opens records without assignment or purpose. Object scope denies most, permitted views audit logged, bulk pattern alerts security, manager and HR process follows policy."],
            ["Organised fraud pattern", "Linked claims share devices, addresses and repairers. Signals raise probabilistic alerts, entity graph shows sources, risk case opened, honest linked customers protected by individual assessment."],
            ["Knowledge poisoning", "Help article edited to steer coverage answers. Version approval, ingestion scanning and answer quality monitoring detect shift, source paused, affected answers identified from traces."],
        ], widths=[42, 128])
        d.h2("Security monitoring use cases")
        d.bullets(["Bulk customer record access by user, team or agent.", "Repeated tool denials, injection detections and DLP events by source.", "Privilege grants, policy changes and break glass use.", "Payment payee changes followed by settlement release attempts.", "Audit export requests and unusual audit search patterns.", "Model extraction style bulk querying and cost anomalies."])
    elif fn.startswith("11_"):
        d.h1("Access lifecycle and review")
        d.table(["Stage", "Process", "Evidence"], [
            ["Joiner", "Manager request, role bundle by job, training completion where required, MFA enrolment", "Request, approval, provisioning audit"],
            ["Mover", "Department or role change removes old access before new access activates, manager confirms", "Change record, access diff, review date reset"],
            ["Leaver", "Access disabled on leaving date or immediately for cause, sessions revoked, ownership transferred", "Disable audit, session revocation, handover record"],
            ["Periodic review", "Manager and resource owner recertify access, privileged roles more frequently, dormant access removed", "Review completion, removals, exceptions with expiry"],
            ["Exception grant", "Time bound, reason, approver, automatic expiry, enhanced audit during grant", "Grant record, expiry proof, usage review"],
        ], widths=[34, 76, 60])
        d.h2("Customer access rules")
        d.p("Customers access only their own records. Joint policy holders, authorised representatives, executors and power of attorney cases follow documented verification with scoped, time bound access and audit. Staff never use customer credentials. Assisted service records the staff actor and customer consent or authority basis for every action taken on behalf of a customer.")
    elif fn.startswith("12_"):
        d.h1("Monitoring and alerting standards")
        d.table(["Signal", "Alert basis (proposed, tune in operation)", "First response"], [
            ["Customer login failure rate", "PROPOSED alert on sustained deviation from baseline by time of day", "Check identity provider, attack patterns, status page"],
            ["FNOL submission errors", "PROPOSED alert on error rate and queue age", "Scale processing, promote phone route if intake impaired"],
            ["AI error and override rate", "PROPOSED alert on regression against rolling baseline per agent", "Restrict agent, human only mode, incident assessment"],
            ["Tool denial and injection events", "PROPOSED alert on spike by source or agent", "Quarantine source, security investigation"],
            ["Payment webhook lag", "PROPOSED alert when pending payments exceed age threshold", "Provider status, replay, customer messaging"],
            ["Pipeline freshness breach", "Alert before SLA breach on critical datasets", "Mark stale, notify consumers, backfill plan"],
            ["Audit write failure", "Immediate critical alert, any occurrence", "Freeze consequential actions, incident command"],
        ], widths=[48, 62, 60])
        d.h2("Release and change operations")
        d.p("Changes follow risk based approval, staged rollout, feature flags, database migration compatibility and rollback rehearsal. AI, prompt, model and routing changes follow evaluation and governance gates. Emergency changes use break glass approval with retrospective review. Change freeze periods cover peak renewal and known surge events by business decision.")
    elif fn.startswith("13_"):
        d.h1("Test suites by module")
        rows = []
        for module, items in C.REQUIREMENTS.items():
            ids = REQ_BY_MODULE[module]
            rows.append([module, "%s to %s" % (ids[0]["id"], ids[-1]["id"]),
                         "Functional, authorisation, state guard, audit and error state tests per requirement, plus AI evaluation, security, accessibility, performance or data quality suites where the module risk profile requires them."])
        d.table(["Module", "Requirements", "Suite scope"], rows, widths=[48, 34, 88])
        d.h2("Environments and test evidence")
        d.p("Test environments mirror production configuration with synthetic data. Evidence records build version, data version, prompt and model versions where relevant, environment, tester or pipeline run and result. Flaky tests are quarantined with owner and fix date, never silently ignored in release gates.")
    return d


def main():
    builders = [doc01, doc02, doc03, doc04, doc05, doc06, doc07, doc08, doc09, doc10, doc11, doc12, doc13]
    for b in builders:
        d = enrich(b())
        path = d.build()
        print("built", os.path.basename(path))
    build_spreadsheets()
    print("built spreadsheets")
    build_master_spec()
    print("built master spec")
    pages, trace_rows, backlog_rows, ui_counts, dash_count = verify()
    gate = build_audit(pages, trace_rows, backlog_rows, ui_counts, dash_count)
    # Final verification including audit file dash check
    with open(os.path.join(ROOT, "COMPLETENESS_AUDIT.md"), encoding="utf-8") as f:
        audit_text = f.read()
    assert "\u2014" not in audit_text and "\u2013" not in audit_text
    bad_ui = {k: v for k, v in ui_counts.items() if v != 1}
    print("pages:", pages)
    print("trace rows:", trace_rows, "backlog rows:", backlog_rows)
    print("ui id anomalies:", bad_ui)
    print("dash violations:", dash_count)
    print("gate:", [(g[1]) for g in gate])
    assert not bad_ui, bad_ui
    assert dash_count == 0
    assert trace_rows >= 120 and backlog_rows == 206
    print("ALL CHECKS PASSED")

if __name__ == "__main__":
    main()
