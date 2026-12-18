"use client";
import React, { useState } from "react";
import { ApiGate, ApprovalControls, Card, ConfidenceIndicator, DataTable, EmptyState, EvidencePanel,
  KeyValueGrid, PageHeader, StatusBadge, autoColumns, useApi } from "./ui";
import { apiFetch } from "@/lib/api";
import { extractList, extractRecord, pick, str, type Json } from "@/lib/types";

// List + detail review workspace used by underwriting and fraud.
// AI analysis is fetched on demand; the human decision is recorded via
// the approvals endpoint when an approval id exists, otherwise the
// analysis result is shown and the user is directed to Approvals.
export function ReviewWorkspace({ title, description, listPath, subjectType, emptyTitle, caution }: {
  title: string; description: string; listPath: string; subjectType: string; emptyTitle: string; caution?: string;
}) {
  const state = useApi(listPath);
  const [selected, setSelected] = useState<Json | null>(null);
  const [analysis, setAnalysis] = useState<Json | null>(null);
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");

  async function analyse() {
    if (!selected) return;
    setBusy(true); setError(""); setNotice("");
    try {
      const res = extractRecord(await apiFetch("/ai/analyse", {
        method: "POST",
        body: { subject_type: subjectType, subject_id: selected.id, application_id: selected.id, alert_id: selected.id },
      }));
      setAnalysis(res);
      setNotice("AI analysis complete. Check citations and confidence before deciding.");
    } catch (err) { setError(err instanceof Error ? err.message : "AI analysis failed."); }
    finally { setBusy(false); }
  }
  async function decide(decision: string, note: string) {
    const approvalId = str(analysis?.approval_id ?? selected?.approval_id ?? "", "");
    if (!approvalId || approvalId === "-") {
      setError("No approval record is attached yet. Run AI analysis first, or record the decision from the Approvals queue.");
      return;
    }
    setBusy(true); setError(""); setNotice("");
    try {
      await apiFetch(`/ai/approvals/${encodeURIComponent(approvalId)}/decision`, {
        method: "POST", body: { decision, note, reason: note },
      });
      setNotice(`Human decision recorded: ${decision}. Written to the audit trail.`);
      state.reload();
    } catch (err) { setError(err instanceof Error ? err.message : "Decision failed."); }
    finally { setBusy(false); }
  }

  return <div>
    <PageHeader title={title} description={description} />
    {caution ? <p className="mb-4 rounded-lg border border-amber-200 bg-amber-50 p-3 text-sm text-amber-900">{caution}</p> : null}
    {notice ? <p role="status" className="mb-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-900 ring-1 ring-emerald-200">{notice}</p> : null}
    {error ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{error}</p> : null}
    <div className="grid gap-6 xl:grid-cols-5">
      <Card title="Queue" className="xl:col-span-3">
        <ApiGate state={state}>{(data) => {
          const rows = extractList(data);
          if (!rows.length) return <EmptyState title={emptyTitle} body="The API returned no records for this queue." />;
          return <div>
            <DataTable rows={rows} columns={autoColumns(rows, 6)} />
            <div className="mt-4">
              <label htmlFor="review-select" className="mb-1 block text-sm font-medium text-slate-700">Open a record to review</label>
              <select id="review-select" className="input" value={selected ? str(selected.id) : ""}
                onChange={(e) => { setSelected(rows.find((r) => str(r.id) === e.target.value) || null); setAnalysis(null); }}>
                <option value="">Select a record...</option>
                {rows.map((r) => <option key={str(r.id)} value={str(r.id)}>
                  {pick(r, ["reference", "id"])} - {pick(r, ["customer_name", "applicant_name", "name", "title", "type", "claim_number"], "Record")} ({pick(r, ["status", "risk_level"], "open")})</option>)}
              </select>
            </div>
          </div>;
        }}</ApiGate>
      </Card>
      <div className="space-y-6 xl:col-span-2">
        <Card title="Detail">
          {!selected ? <EmptyState title="Select a record" body="Choose an item from the queue to see full detail, risk signals and related information." />
            : <div className="space-y-4">
              <div className="flex flex-wrap gap-2">
                <StatusBadge value={pick(selected, ["status"], "Open")} />
                <StatusBadge value={pick(selected, ["risk_level", "risk"], "Risk not scored")} />
              </div>
              <KeyValueGrid record={selected} />
            </div>}
        </Card>
        <Card title="AI analysis and recommendation"
          action={selected ? <button type="button" disabled={busy} onClick={analyse} className="btn-primary">
            {busy ? "Analysing..." : analysis ? "Re-run" : "Run AI analysis"}</button> : undefined}>
          {!selected ? <p className="text-sm text-slate-600">Select a record first.</p>
            : !analysis ? <p className="text-sm text-slate-600">Run analysis for a cited recommendation with confidence, risk signals and missing information. It is a recommendation only; you decide.</p>
            : <div className="space-y-4">
              <p className="text-sm text-slate-700">{pick(analysis, ["summary", "recommendation", "conclusion"], "No summary returned.")}</p>
              <KeyValueGrid record={analysis} exclude={["citations", "evidence", "sources", "summary"]} />
              <ConfidenceIndicator value={analysis.confidence ?? analysis.confidence_score} />
              <EvidencePanel items={analysis.citations ?? analysis.evidence ?? analysis.sources} />
            </div>}
        </Card>
        {selected ? <Card title="Human decision">
          <ApprovalControls busy={busy} onDecision={(d, note) => void decide(d, note)} />
        </Card> : null}
      </div>
    </div>
  </div>;
}
