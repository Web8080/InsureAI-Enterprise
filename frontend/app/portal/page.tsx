"use client";
import React from "react";
import Link from "next/link";
import { ApiGate, Card, DataTable, EmptyState, PageHeader, StatGrid, StatusBadge, autoColumns, useApi } from "@/components/ui";
import { extractRecord, isRecord, pick, type Json } from "@/lib/types";

function nestedList(rec: Json, keys: string[]): Json[] {
  for (const k of keys) {
    const v = rec[k];
    if (Array.isArray(v)) return v.filter(isRecord);
    if (isRecord(v)) { const inner = nestedList(v, ["items", "data", "recent", "list"]); if (inner.length) return inner; }
  }
  return [];
}

export default function PortalDashboard() {
  const state = useApi("/customer/dashboard");
  return <div>
    <PageHeader title="Your dashboard"
      description="Active policies, open claims, outstanding actions, recent documents, upcoming payments and messages, from your account record."
      action={<Link href="/portal/claims/new" className="btn-primary">Report a claim</Link>} />
    <ApiGate state={state}>{(data) => {
      const rec = extractRecord(data);
      const policies = nestedList(rec, ["active_policies", "policies", "recent_policies"]);
      const claims = nestedList(rec, ["open_claims", "claims", "recent_claims"]);
      const actions = nestedList(rec, ["outstanding_actions", "actions", "tasks", "next_actions"]);
      const documents = nestedList(rec, ["recent_documents", "documents"]);
      const payments = nestedList(rec, ["upcoming_payments", "payments", "next_payments"]);
      const messages = nestedList(rec, ["recent_messages", "messages", "notifications"]);
      const sections: Array<[string, Json[], string]> = [
        ["Active policies", policies, "/portal/policies"],
        ["Open claims", claims, "/portal/claims"],
        ["Outstanding actions", actions, "/portal/notifications"],
        ["Recent documents", documents, "/portal/documents"],
        ["Upcoming payments", payments, "/portal/payments"],
        ["Recent messages", messages, "/portal/messages"],
      ];
      return <div className="space-y-6">
        <StatGrid record={rec} hrefs={{ active_policies: "/portal/policies", open_claims: "/portal/claims" }} />
        {actions.length ? <div role="alert" className="rounded-xl border border-amber-200 bg-amber-50 p-4 text-sm text-amber-900">
          <strong>{actions.length} outstanding action{actions.length === 1 ? "" : "s"}</strong> need your attention. The first is: {pick(actions[0], ["title", "action", "description", "name"], "see below")}.</div> : null}
        <div className="grid gap-6 xl:grid-cols-2">
          {sections.map(([title, rows, href]) => <Card key={title} title={title}
            action={<Link href={href} className="text-sm font-medium text-teal-800 underline-offset-2 hover:underline">View all</Link>}>
            {rows.length
              ? <DataTable rows={rows.slice(0, 5)} columns={autoColumns(rows, 4)} searchable={false} pageSize={5}
                  rowHref={(r) => r.id !== undefined && title.includes("policies") ? `/portal/policies/${r.id}`
                    : r.id !== undefined && title.includes("claims") ? `/portal/claims/${r.id}` : null} />
              : <EmptyState title={`No ${title.toLowerCase()}`} body="Nothing to show here right now. Use View all to check the full section." />}
          </Card>)}
        </div>
        <Card title="Quick actions">
          <div className="flex flex-wrap gap-2">
            <Link href="/portal/claims/new" className="btn-primary">Report a claim</Link>
            <Link href="/portal/policies" className="btn-secondary">View policies</Link>
            <Link href="/portal/documents" className="btn-secondary">Documents</Link>
            <Link href="/portal/messages" className="btn-secondary">Message us</Link>
            <Link href="/portal/security" className="btn-secondary">Account security</Link>
          </div>
          <p className="mt-3 text-sm text-slate-500">Claim status uses six stages from Submitted to Settlement. <StatusBadge value="In review" /> means a handler is actively working on it.</p>
        </Card>
      </div>;
    }}</ApiGate>
  </div>;
}
