"use client";
import React, { useState } from "react";
import { ApiGate, BarChart, Card, DataTable, DonutChart, EmptyState, KeyValueGrid, PageHeader, RecordList, StatGrid, Tabs, autoColumns, pointsFrom, useApi } from "./ui";
import { extractList, extractRecord, type Json } from "@/lib/types";

export interface ModuleTab {
  label: string;
  path?: string;               // API endpoint for a table or summary
  kind?: "table" | "summary" | "chart" | "custom";
  description?: string;
  rowHref?: (row: Json) => string | null;
  render?: () => React.ReactNode;
}

// Tabbed module page: each tab is a real API-backed view with loading,
// empty, error and permission-denied states handled by ApiGate/RecordList.
export function ModulePage({ title, description, tabs, action }: {
  title: string; description: string; tabs: ModuleTab[]; action?: React.ReactNode;
}) {
  const [active, setActive] = useState(tabs[0]?.label || "");
  const tab = tabs.find((t) => t.label === active) || tabs[0];
  return <div>
    <PageHeader title={title} description={description} action={action} />
    <Tabs tabs={tabs.map((t) => t.label)} active={tab.label} onChange={setActive} />
    {tab.description ? <p className="mb-4 max-w-3xl text-sm text-slate-600">{tab.description}</p> : null}
    <Card>{tab.render ? tab.render()
      : tab.kind === "summary" && tab.path ? <SummaryView path={tab.path} />
      : tab.kind === "chart" && tab.path ? <ChartView path={tab.path} />
      : tab.path ? <RecordList path={tab.path} rowHref={tab.rowHref} emptyTitle={`No ${tab.label.toLowerCase()} records`} />
      : <EmptyState title="Not configured" body="This section has no data source configured yet." />}
    </Card>
  </div>;
}

export function SummaryView({ path }: { path: string }) {
  const state = useApi(path);
  return <ApiGate state={state}>{(data) => {
    const rows = extractList(data);
    const rec = extractRecord(data);
    return <div className="space-y-6">
      <StatGrid record={rec} />
      {rows.length ? <DataTable rows={rows} columns={autoColumns(rows)} /> : null}
      {!rows.length && Object.keys(rec).length ? <KeyValueGrid record={rec} /> : null}
    </div>;
  }}</ApiGate>;
}

export function ChartView({ path }: { path: string }) {
  const state = useApi(path);
  return <ApiGate state={state}>{(data) => {
    const rows = extractList(data);
    const rec = extractRecord(data);
    const series = rows.length ? rows : Object.entries(rec)
      .filter(([, v]) => typeof v === "number")
      .map(([k, v]) => ({ label: k, value: v as number }));
    const points = pointsFrom(series as Json[], ["label", "name", "category", "status", "date", "month", "type"], ["value", "count", "total", "amount"]);
    return <div className="space-y-8">
      <div className="grid gap-8 lg:grid-cols-2">
        <BarChart data={points} title="Volume by category" />
        <DonutChart data={points} title="Share by category" />
      </div>
      {rows.length ? <DataTable rows={rows} columns={autoColumns(rows)} /> : null}
      {!rows.length && !points.length ? <EmptyState title="No analytics data" body="The API returned no series for this view." /> : null}
    </div>;
  }}</ApiGate>;
}
