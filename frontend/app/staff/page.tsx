"use client";
import React from "react";
import Link from "next/link";
import { ApiGate, BarChart, Card, DataTable, DonutChart, EmptyState, PageHeader, StatGrid, autoColumns, pointsFrom, useApi } from "@/components/ui";
import { extractRecord, isRecord, type Json } from "@/lib/types";

function nestedList(rec: Json, keys: string[]): Json[] {
  for (const k of keys) {
    const v = rec[k];
    if (Array.isArray(v) && v.length && isRecord(v[0])) return v.filter(isRecord);
    if (isRecord(v)) { const inner = nestedList(v, ["items", "data", "recent", "list", "series"]); if (inner.length) return inner; }
  }
  return [];
}

export default function StaffDashboard() {
  const state = useApi("/staff/dashboard");
  return <div>
    <PageHeader title="Operations dashboard"
      description="Today's claims, open work, high risk cases, pending reviews, SLA breaches, AI escalations, risk alerts and outstanding tasks. All figures come from the API."
      action={<div className="flex gap-2"><Link href="/staff/claims" className="btn-primary">Claims queue</Link>
        <Link href="/staff/approvals" className="btn-secondary">Approvals</Link></div>} />
    <ApiGate state={state}>{(data) => {
      const rec = extractRecord(data);
      const byStatus = nestedList(rec, ["claims_by_status", "by_status", "status_breakdown", "claims_series", "daily_claims", "trend"]);
      const points = pointsFrom(byStatus, ["label", "status", "name", "date", "day"], ["value", "count", "total"]);
      const recentClaims = nestedList(rec, ["recent_claims", "latest_claims", "claims"]);
      const tasks = nestedList(rec, ["outstanding_tasks", "tasks", "my_tasks"]);
      const alerts = nestedList(rec, ["fraud_alerts", "risk_alerts", "alerts", "ai_escalations", "escalations"]);
      return <div className="space-y-6">
        <StatGrid record={rec} max={8} hrefs={{
          open_claims: "/staff/claims", claims_today: "/staff/claims", todays_claims: "/staff/claims",
          pending_reviews: "/staff/approvals", ai_escalations: "/staff/approvals",
          fraud_alerts: "/staff/fraud", outstanding_tasks: "/staff/tasks", sla_breaches: "/staff/claims",
        }} />
        <div className="grid gap-6 xl:grid-cols-2">
          <Card title="Claims volume and mix">
            {points.length ? <div className="space-y-8"><BarChart data={points} title="Claims by category" />
              <DonutChart data={points} title="Share by category" /></div>
              : <EmptyState title="No series returned" body="The dashboard API returned summary figures but no chart series. Open Analytics for detailed breakdowns." />}
          </Card>
          <Card title="Risk alerts and AI escalations" action={<Link href="/staff/fraud" className="text-sm font-medium text-teal-800 underline-offset-2 hover:underline">Fraud and risk</Link>}>
            {alerts.length ? <DataTable rows={alerts.slice(0, 6)} columns={autoColumns(alerts, 4)} searchable={false} pageSize={6} />
              : <EmptyState title="No alerts in summary" body="Potential anomalies and AI escalations appear here when the API returns them. Check Fraud and risk and Approvals for the full queues." />}
            <p className="mt-3 text-xs text-slate-500">Risk signals are probabilistic. A potential anomaly is a reason to investigate, never proof of wrongdoing.</p>
          </Card>
          <Card title="Recent claims" action={<Link href="/staff/claims" className="text-sm font-medium text-teal-800 underline-offset-2 hover:underline">Full queue</Link>}>
            {recentClaims.length ? <DataTable rows={recentClaims.slice(0, 6)} columns={autoColumns(recentClaims, 4)} searchable={false} pageSize={6}
              rowHref={(r) => r.id !== undefined ? `/staff/claims/${r.id}` : null} />
              : <EmptyState title="No recent claims in summary" body="Open the claims queue for the live list with search and filters." />}
          </Card>
          <Card title="Outstanding tasks" action={<Link href="/staff/tasks" className="text-sm font-medium text-teal-800 underline-offset-2 hover:underline">All tasks</Link>}>
            {tasks.length ? <DataTable rows={tasks.slice(0, 6)} columns={autoColumns(tasks, 4)} searchable={false} pageSize={6} />
              : <EmptyState title="No tasks in summary" body="Your assigned tasks and SLA deadlines are on the Tasks page." />}
          </Card>
        </div>
      </div>;
    }}</ApiGate>
  </div>;
}
