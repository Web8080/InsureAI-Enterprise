"use client";
import React, { useMemo, useState } from "react";
import { ApiGate, DataTable, Field, PageHeader, StatusBadge, useApi } from "@/components/ui";
import { extractList, fmtDate, fmtMoney, pick, str } from "@/lib/types";

const STATUSES = ["", "submitted", "initial_review", "evidence_review", "assessment", "decision", "settlement", "closed", "rejected"];
const RISKS = ["", "low", "medium", "high", "critical"];

export default function Page() {
  const [status, setStatus] = useState("");
  const [risk, setRisk] = useState("");
  const [assignee, setAssignee] = useState("");
  const query = new URLSearchParams();
  if (status) query.set("status", status);
  if (risk) query.set("risk_level", risk);
  const state = useApi(`/staff/claims${query.toString() ? `?${query.toString()}` : ""}`);
  return <div>
    <PageHeader title="Claims queue" description="Search and filter live claims. Select a claim to open the handler workspace with evidence, AI analysis and approval actions." />
    <div className="mb-4 grid gap-3 rounded-xl border border-slate-200 bg-white p-4 shadow-sm sm:grid-cols-3">
      <Field label="Status filter">
        <select className="input" value={status} onChange={(e) => setStatus(e.target.value)}>
          {STATUSES.map((s) => <option key={s} value={s}>{s ? s.replace(/_/g, " ") : "All statuses"}</option>)}</select></Field>
      <Field label="Risk filter">
        <select className="input" value={risk} onChange={(e) => setRisk(e.target.value)}>
          {RISKS.map((s) => <option key={s} value={s}>{s || "All risk levels"}</option>)}</select></Field>
      <Field label="Assignee contains">
        <input className="input" value={assignee} onChange={(e) => setAssignee(e.target.value)} placeholder="Handler name or email" /></Field>
    </div>
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <ApiGate state={state}>{(data) => {
        let rows = extractList(data);
        if (status) rows = rows.filter((r) => str(r.status ?? r.stage, "").toLowerCase().replace(/ /g, "_") === status);
        if (risk) rows = rows.filter((r) => str(r.risk_level ?? r.risk, "").toLowerCase() === risk);
        if (assignee.trim()) rows = rows.filter((r) =>
          str(r.assignee ?? r.assigned_to ?? r.handler, "").toLowerCase().includes(assignee.trim().toLowerCase()));
        return <DataTable rows={rows} emptyTitle="No claims match"
          rowHref={(r) => r.id !== undefined ? `/staff/claims/${r.id}` : null}
          columns={[
            { key: "claim_number", label: "Claim", render: (r) => pick(r, ["claim_number", "reference", "id"]) },
            { key: "customer", label: "Customer", render: (r) => pick(r, ["customer_name", "customer", "claimant_name", "full_name"]) },
            { key: "type", label: "Type", render: (r) => pick(r, ["claim_type", "type", "incident_type"]) },
            { key: "status", label: "Status", render: (r) => <StatusBadge value={pick(r, ["status", "stage"], "Unknown")} /> },
            { key: "risk", label: "Risk", render: (r) => <StatusBadge value={pick(r, ["risk_level", "risk"], "Not scored")} /> },
            { key: "amount", label: "Estimated / reserved", render: (r) => fmtMoney(r.estimated_amount ?? r.reserve_amount ?? r.amount) },
            { key: "assignee", label: "Handler", render: (r) => pick(r, ["assignee", "assigned_to", "handler"], "Unassigned") },
            { key: "sla", label: "SLA due", render: (r) => fmtDate(pick(r, ["sla_due_at", "sla_deadline", "due_date", "updated_at"])) },
          ]} />;
      }}</ApiGate>
    </div>
  </div>;
}
