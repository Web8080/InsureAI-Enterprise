"use client";
import React, { useState } from "react";
import { ApiGate, ApprovalControls, Card, ConfidenceIndicator, DataTable, EmptyState, EvidencePanel,
  KeyValueGrid, PageHeader, StatusBadge, useApi } from "@/components/ui";
import { apiFetch } from "@/lib/api";
import { extractList, fmtDate, pick, str, type Json } from "@/lib/types";

export default function Page() {
  const state = useApi("/ai/approvals");
  const [selected, setSelected] = useState<Json | null>(null);
  const [busy, setBusy] = useState(false);
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");

  async function decide(decision: string, note: string) {
    if (!selected || selected.id === undefined) return;
    setBusy(true); setError(""); setNotice("");
    try {
      await apiFetch(`/ai/approvals/${encodeURIComponent(str(selected.id))}/decision`, {
        method: "POST", body: { decision, note, reason: note },
      });
      setNotice(`Decision recorded for approval ${str(selected.id)}: ${decision}.`);
      setSelected(null); state.reload();
    } catch (err) { setError(err instanceof Error ? err.message : "Decision failed."); }
    finally { setBusy(false); }
  }

  return <div>
    <PageHeader title="Human-in-the-loop approvals"
      description="AI recommendations waiting for a human decision. Approve, reject, modify, request information or escalate, with evidence and confidence attached." />
    {notice ? <p role="status" className="mb-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-900 ring-1 ring-emerald-200">{notice}</p> : null}
    {error ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{error}</p> : null}
    <div className="grid gap-6 xl:grid-cols-5">
      <Card title="Approval queue" className="xl:col-span-3">
        <ApiGate state={state}>{(data) => {
          const rows = extractList(data);
          if (!rows.length) return <EmptyState title="Queue is clear" body="No AI recommendations are waiting for a human decision." />;
          return <div>
            <DataTable rows={rows} columns={[
              { key: "id", label: "Approval", render: (r) => pick(r, ["reference", "id"]) },
              { key: "type", label: "Type", render: (r) => pick(r, ["type", "subject_type", "category", "action"]) },
              { key: "subject", label: "Subject", render: (r) => pick(r, ["subject", "title", "summary", "claim_number"], "-") },
              { key: "status", label: "Status", render: (r) => <StatusBadge value={pick(r, ["status"], "Pending")} /> },
              { key: "risk", label: "Risk", render: (r) => <StatusBadge value={pick(r, ["risk_level", "risk"], "Not scored")} /> },
              { key: "created_at", label: "Created", render: (r) => fmtDate(pick(r, ["created_at"])) },
            ]} />
            <div className="mt-4">
              <label htmlFor="approval-select" className="mb-1 block text-sm font-medium text-slate-700">Open an approval to decide</label>
              <select id="approval-select" className="input" value={selected ? str(selected.id) : ""}
                onChange={(e) => setSelected(rows.find((r) => str(r.id) === e.target.value) || null)}>
                <option value="">Select an approval...</option>
                {rows.map((r) => <option key={str(r.id)} value={str(r.id)}>
                  {pick(r, ["reference", "id"])} - {pick(r, ["type", "subject_type", "title", "summary"], "AI recommendation")} ({pick(r, ["status"], "pending")})</option>)}
              </select>
            </div>
          </div>;
        }}</ApiGate>
      </Card>
      <Card title="Decision panel" className="xl:col-span-2">
        {!selected ? <EmptyState title="Select an approval" body="Choose an item from the queue to see its recommendation, evidence, confidence and decision controls." />
          : <div className="space-y-4">
            <KeyValueGrid record={selected} exclude={["citations", "evidence", "sources"]} />
            <ConfidenceIndicator value={selected.confidence ?? selected.confidence_score} />
            <EvidencePanel items={selected.citations ?? selected.evidence ?? selected.sources} />
            <ApprovalControls busy={busy} onDecision={(d, note) => void decide(d, note)} />
          </div>}
      </Card>
    </div>
  </div>;
}
