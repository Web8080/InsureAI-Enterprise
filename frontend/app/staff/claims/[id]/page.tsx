"use client";
import React, { useState } from "react";
import Link from "next/link";
import { ApprovalControls, ApiGate, Card, ConfidenceIndicator, EvidencePanel, KeyValueGrid, PageHeader,
  RecordList, StatusBadge, Timeline, useApi } from "@/components/ui";
import { ClaimTracker } from "@/components/claim";
import { apiFetch } from "@/lib/api";
import { extractList, extractRecord, isRecord, pick, str, type Json } from "@/lib/types";

function subRecord(rec: Json, keys: string[]): Json {
  for (const k of keys) if (isRecord(rec[k])) return rec[k] as Json;
  return {};
}
function textList(v: unknown): string[] {
  if (Array.isArray(v)) return v.map((x) => str(x, "")).filter(Boolean);
  if (typeof v === "string" && v) return [v];
  return [];
}

export default function Page({ params }: { params: { id: string } }) {
  const id = encodeURIComponent(params.id);
  const claim = useApi(`/claims/${id}`);
  const timeline = useApi(`/claims/${id}/timeline`);
  const [analysis, setAnalysis] = useState<Json | null>(null);
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");

  async function runAnalysis() {
    setBusy(true); setError(""); setNotice("");
    try {
      const res = extractRecord(await apiFetch("/ai/analyse", {
        method: "POST", body: { claim_id: params.id, subject_type: "claim", subject_id: params.id },
      }));
      setAnalysis(res);
      setNotice("AI analysis complete. Review the citations and confidence before deciding.");
    } catch (err) { setError(err instanceof Error ? err.message : "AI analysis failed."); }
    finally { setBusy(false); }
  }
  async function decide(decision: string, note: string, approvalId: string) {
    if (!approvalId) {
      setError("No approval record is attached to this claim yet. Run AI analysis, or decide from the Approvals queue where the approval item lives.");
      return;
    }
    setBusy(true); setError(""); setNotice("");
    try {
      await apiFetch(`/ai/approvals/${encodeURIComponent(approvalId)}/decision`, {
        method: "POST", body: { decision, note, reason: note },
      });
      setNotice(`Decision recorded: ${decision}. It has been written to the audit trail.`);
      claim.reload(); timeline.reload();
    } catch (err) { setError(err instanceof Error ? err.message : "Decision failed."); }
    finally { setBusy(false); }
  }

  return <div>
    <PageHeader title="Claim workspace" description="Customer, policy, incident, evidence, AI analysis, communications, timeline and audit in one place. AI recommends, you decide."
      action={<div className="flex gap-2"><Link href="/staff/claims" className="btn-secondary">Claims queue</Link>
        <Link href="/staff/approvals" className="btn-secondary">Approvals queue</Link></div>} />
    {notice ? <p role="status" className="mb-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-900 ring-1 ring-emerald-200">{notice}</p> : null}
    {error ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{error}</p> : null}
    <ApiGate state={claim}>{(data) => {
      const rec = extractRecord(data);
      const customer = subRecord(rec, ["customer", "claimant", "policyholder"]);
      const policy = subRecord(rec, ["policy"]);
      const incident = subRecord(rec, ["incident"]);
      const embeddedAi = subRecord(rec, ["ai_analysis", "analysis", "ai"]);
      const ai: Json = analysis || (Object.keys(embeddedAi).length ? embeddedAi : {});
      const approvalId = str(ai.approval_id ?? rec.approval_id ?? ai.id ?? "", "");
      const status = pick(rec, ["status", "stage"], "Submitted");
      const missing = textList(ai.missing_information ?? ai.missing_info ?? ai.missing);
      const exclusions = textList(ai.exclusions ?? ai.potential_exclusions);
      const humanReview = ai.human_review_required ?? ai.requires_human_review ?? ai.human_review;
      return <div className="space-y-6">
        <Card title={pick(rec, ["claim_number", "reference"], `Claim ${params.id}`)} action={<StatusBadge value={status} />}>
          <ClaimTracker status={status} />
          <div className="mt-5"><KeyValueGrid record={rec} exclude={["customer", "policy", "incident", "ai_analysis", "analysis", "documents", "timeline"]} /></div>
        </Card>
        <div className="grid gap-6 xl:grid-cols-3">
          <Card title="Customer">{Object.keys(customer).length ? <KeyValueGrid record={customer} />
            : <p className="text-sm text-slate-600">Customer: {pick(rec, ["customer_name", "claimant_name", "full_name"], "not embedded in claim record")}. See Customers for the full record.</p>}</Card>
          <Card title="Policy">{Object.keys(policy).length ? <KeyValueGrid record={policy} />
            : <p className="text-sm text-slate-600">Policy: {pick(rec, ["policy_number", "policy_id"], "not embedded in claim record")}. Verify cover against the policy wording before deciding.</p>}</Card>
          <Card title="Incident">{Object.keys(incident).length ? <KeyValueGrid record={incident} />
            : <KeyValueGrid record={{ incident_type: rec.incident_type ?? rec.claim_type, incident_date: rec.incident_date,
                location: rec.location, description: rec.description, estimated_amount: rec.estimated_amount }} />}</Card>
        </div>
        <div className="grid gap-6 xl:grid-cols-2">
          <Card title="AI analysis" action={<button type="button" disabled={busy} onClick={runAnalysis} className="btn-primary">
            {busy ? "Analysing..." : Object.keys(ai).length ? "Re-run analysis" : "Run AI analysis"}</button>}>
            {!Object.keys(ai).length
              ? <p className="text-sm text-slate-600">No AI analysis is attached to this claim yet. Run analysis to get a cited summary, coverage assessment, potential exclusions, missing information, risk signals and a confidence level. Output is a recommendation only.</p>
              : <div className="space-y-4">
                <div><h3 className="text-sm font-semibold text-navy-900">Summary</h3>
                  <p className="mt-1 text-sm text-slate-700">{pick(ai, ["summary", "recommendation", "conclusion"], "No summary returned.")}</p></div>
                <div><h3 className="text-sm font-semibold text-navy-900">Coverage assessment</h3>
                  <p className="mt-1 text-sm text-slate-700">{pick(ai, ["coverage", "coverage_assessment", "cover_assessment"], "No coverage assessment returned.")}</p></div>
                <div className="grid gap-4 sm:grid-cols-2">
                  <div><h3 className="text-sm font-semibold text-navy-900">Potential exclusions</h3>
                    {exclusions.length ? <ul className="mt-1 list-disc pl-5 text-sm text-slate-700">{exclusions.map((x) => <li key={x}>{x}</li>)}</ul>
                      : <p className="mt-1 text-sm text-slate-600">None identified. Still check the wording.</p>}</div>
                  <div><h3 className="text-sm font-semibold text-navy-900">Missing information</h3>
                    {missing.length ? <ul className="mt-1 list-disc pl-5 text-sm text-slate-700">{missing.map((x) => <li key={x}>{x}</li>)}</ul>
                      : <p className="mt-1 text-sm text-slate-600">Nothing flagged as missing.</p>}</div>
                </div>
                <div className="flex flex-wrap items-center gap-3">
                  <span className="text-sm text-slate-600">Risk signal:</span>
                  <StatusBadge value={pick(ai, ["risk_level", "risk", "risk_score"], "Not scored")} />
                  <span className="text-sm text-slate-600">Human review:</span>
                  <StatusBadge value={humanReview === undefined ? "Required for consequential decisions" : humanReview ? "Required" : "Not flagged"} />
                </div>
                <ConfidenceIndicator value={ai.confidence ?? ai.confidence_score} />
                <EvidencePanel items={ai.citations ?? ai.evidence ?? ai.sources} />
              </div>}
          </Card>
          <Card title="Human decision">
            <p className="mb-4 text-sm text-slate-600">Approve, reject, modify, request information or escalate. The decision, your note and your identity are written to the audit trail.</p>
            <ApprovalControls busy={busy} onDecision={(d, note) => void decide(d, note, approvalId === "-" ? "" : approvalId)} />
          </Card>
          <Card title="Evidence and documents">
            <RecordList path={`/documents?claim_id=${id}`} emptyTitle="No documents on this claim" />
          </Card>
          <Card title="Communications">
            <RecordList path={`/communications/messages?claim_id=${id}`} emptyTitle="No messages on this claim" />
          </Card>
          <Card title="Timeline">
            <ApiGate state={timeline}>{(t) => <Timeline items={extractList(t)} />}</ApiGate>
          </Card>
          <Card title="Audit trail">
            <RecordList path={`/audit/events?entity_id=${id}`} emptyTitle="No audit events returned" />
          </Card>
        </div>
      </div>;
    }}</ApiGate>
  </div>;
}
