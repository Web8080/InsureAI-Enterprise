"use client";
import React, { useCallback, useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { apiFetch, ApiError } from "@/lib/api";
import { extractList, extractRecord, fmtDate, fmtMoney, isRecord, num, pick, str, titleCase, type Json } from "@/lib/types";

// ---------- data hook ----------
export interface ApiState<T> { data: T | null; loading: boolean; error: ApiError | null; reload: () => void; }
export function useApi<T = unknown>(path: string | null): ApiState<T> {
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState<boolean>(!!path);
  const [error, setError] = useState<ApiError | null>(null);
  const [nonce, setNonce] = useState(0);
  const reload = useCallback(() => setNonce((n) => n + 1), []);
  useEffect(() => {
    if (!path) { setLoading(false); return; }
    const ctrl = new AbortController();
    setLoading(true); setError(null);
    apiFetch<T>(path, { signal: ctrl.signal })
      .then((d) => { setData(d); setLoading(false); })
      .catch((e: unknown) => {
        if (e instanceof DOMException && e.name === "AbortError") return;
        setError(e instanceof ApiError ? e : new ApiError("Something went wrong loading this data.", 0));
        setLoading(false);
      });
    return () => ctrl.abort();
  }, [path, nonce]);
  return { data, loading, error, reload };
}

// ---------- states ----------
export function LoadingState({ label = "Loading" }: { label?: string }) {
  return <div role="status" aria-live="polite" className="flex items-center gap-3 rounded-xl border border-slate-200 bg-white p-6 text-sm text-slate-600">
    <span aria-hidden className="h-5 w-5 animate-spin rounded-full border-2 border-slate-300 border-t-teal-700" />{label}...</div>;
}
export function EmptyState({ title = "Nothing here yet", body = "When records are available they will appear here.", action }: { title?: string; body?: string; action?: React.ReactNode }) {
  return <div className="rounded-xl border border-dashed border-slate-300 bg-white p-8 text-center">
    <p className="font-semibold text-slate-800">{title}</p><p className="mx-auto mt-1 max-w-md text-sm text-slate-500">{body}</p>
    {action ? <div className="mt-4">{action}</div> : null}</div>;
}
export function ErrorState({ error, onRetry }: { error: ApiError; onRetry?: () => void }) {
  const denied = error.status === 401 || error.status === 403;
  const offline = error.status === 0;
  return <div role="alert" className="rounded-xl border border-red-200 bg-red-50 p-6">
    <p className="font-semibold text-red-900">{denied ? "Permission denied" : offline ? "API unavailable" : "Could not load this data"}</p>
    <p className="mt-1 text-sm text-red-800">{error.message}</p>
    {denied ? <p className="mt-2 text-sm text-red-800">Your role may not include access to this area. If you believe this is wrong, contact your administrator.</p> : null}
    <div className="mt-4 flex gap-2">
      {onRetry ? <button onClick={onRetry} className="btn-secondary">Retry</button> : null}
      {denied ? <Link href="/login" className="btn-primary">Sign in</Link> : null}
    </div></div>;
}
export function ApiGate<T>({ state, children, emptyTitle, emptyBody }: {
  state: ApiState<T>; children: (data: T) => React.ReactNode; emptyTitle?: string; emptyBody?: string;
}) {
  if (state.loading) return <LoadingState />;
  if (state.error) return <ErrorState error={state.error} onRetry={state.reload} />;
  if (state.data === null || state.data === undefined) return <EmptyState title={emptyTitle} body={emptyBody} />;
  return <>{children(state.data)}</>;
}

// ---------- primitives ----------
export function StatusBadge({ value }: { value: unknown }) {
  const label = str(value, "Unknown");
  const v = label.toLowerCase();
  let cls = "bg-slate-100 text-slate-700 ring-slate-200";
  if (/(approved|active|paid|settled|complete|success|healthy|verified|resolved|closed)/.test(v)) cls = "bg-emerald-50 text-emerald-800 ring-emerald-200";
  else if (/(pending|review|progress|open|awaiting|submitted|processing|scheduled)/.test(v)) cls = "bg-amber-50 text-amber-800 ring-amber-200";
  else if (/(reject|declin|denied|failed|breach|critical|high|overdue|locked|error)/.test(v)) cls = "bg-red-50 text-red-800 ring-red-200";
  else if (/(medium|elevated|anomaly|flag)/.test(v)) cls = "bg-orange-50 text-orange-800 ring-orange-200";
  return <span className={`inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium ring-1 ${cls}`}>{titleCase(label)}</span>;
}

export function StatCard({ label, value, hint, href }: { label: string; value: React.ReactNode; hint?: string; href?: string }) {
  const inner = <>
    <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">{label}</p>
    <p className="mt-1 text-3xl font-bold text-navy-900">{value}</p>
    {hint ? <p className="mt-1 text-xs text-slate-500">{hint}</p> : null}</>;
  const cls = "block rounded-xl border border-slate-200 bg-white p-5 shadow-sm";
  return href ? <Link href={href} className={`${cls} transition hover:border-teal-600 focus:outline-none focus:ring-2 focus:ring-teal-600`}>{inner}</Link>
    : <div className={cls}>{inner}</div>;
}

export function Card({ title, children, action, className = "" }: { title?: string; children: React.ReactNode; action?: React.ReactNode; className?: string }) {
  return <section className={`rounded-xl border border-slate-200 bg-white p-5 shadow-sm ${className}`}>
    {title ? <div className="mb-4 flex flex-wrap items-center justify-between gap-2">
      <h2 className="text-base font-semibold text-navy-900">{title}</h2>{action}</div> : null}
    {children}</section>;
}

export function PageHeader({ title, description, action }: { title: string; description?: string; action?: React.ReactNode }) {
  return <div className="mb-6 flex flex-wrap items-start justify-between gap-3">
    <div><h1 className="text-2xl font-bold tracking-tight text-navy-900">{title}</h1>
      {description ? <p className="mt-1 max-w-3xl text-sm text-slate-600">{description}</p> : null}</div>
    {action}</div>;
}

export function SearchBar({ value, onChange, label = "Search", placeholder = "Search..." }: {
  value: string; onChange: (v: string) => void; label?: string; placeholder?: string;
}) {
  return <div className="min-w-[220px] flex-1">
    <label htmlFor={`search-${label}`} className="sr-only">{label}</label>
    <input id={`search-${label}`} type="search" value={value} placeholder={placeholder}
      onChange={(e) => onChange(e.target.value)} className="input" /></div>;
}

export function Field({ label, error, children, hint }: { label: string; error?: string; hint?: string; children: React.ReactNode }) {
  return <div>
    <span className="mb-1 block text-sm font-medium text-slate-700">{label}</span>
    {children}
    {hint && !error ? <p className="mt-1 text-xs text-slate-500">{hint}</p> : null}
    {error ? <p role="alert" className="mt-1 text-xs font-medium text-red-700">{error}</p> : null}
  </div>;
}

// ---------- table ----------
export interface Column { key: string; label: string; render?: (row: Json) => React.ReactNode; }
export function DataTable({ rows, columns, rowHref, emptyTitle = "No records", searchable = true, pageSize = 10 }: {
  rows: Json[]; columns: Column[]; rowHref?: (row: Json) => string | null; emptyTitle?: string; searchable?: boolean; pageSize?: number;
}) {
  const [q, setQ] = useState(""); const [page, setPage] = useState(0);
  const filtered = useMemo(() => {
    if (!q.trim()) return rows;
    const needle = q.toLowerCase();
    return rows.filter((r) => Object.values(r).some((v) => str(v, "").toLowerCase().includes(needle)));
  }, [rows, q]);
  const pages = Math.max(1, Math.ceil(filtered.length / pageSize));
  const safePage = Math.min(page, pages - 1);
  const slice = filtered.slice(safePage * pageSize, safePage * pageSize + pageSize);
  if (!rows.length) return <EmptyState title={emptyTitle} body="No records were returned by the API for this view." />;
  return <div>
    {searchable ? <div className="mb-3 flex items-center gap-3"><SearchBar value={q} onChange={(v) => { setQ(v); setPage(0); }} />
      <span className="text-xs text-slate-500">{filtered.length} record{filtered.length === 1 ? "" : "s"}</span></div> : null}
    <div className="overflow-x-auto rounded-lg border border-slate-200">
      <table className="min-w-full divide-y divide-slate-200 text-sm">
        <thead className="bg-slate-50"><tr>{columns.map((c) => <th key={c.key} scope="col" className="px-4 py-2.5 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">{c.label}</th>)}</tr></thead>
        <tbody className="divide-y divide-slate-100 bg-white">
          {slice.map((row, i) => {
            const href = rowHref ? rowHref(row) : null;
            return <tr key={str(row.id ?? row.uuid ?? i)} className="hover:bg-slate-50">
              {columns.map((c, ci) => <td key={c.key} className="max-w-[320px] truncate px-4 py-2.5 text-slate-700">
                {ci === 0 && href ? <Link href={href} className="font-medium text-teal-800 underline-offset-2 hover:underline focus:outline-none focus:ring-2 focus:ring-teal-600">{c.render ? c.render(row) : str(row[c.key])}</Link>
                  : c.render ? c.render(row) : str(row[c.key])}</td>)}
            </tr>;
          })}
          {!slice.length ? <tr><td colSpan={columns.length} className="px-4 py-6 text-center text-slate-500">No records match your search.</td></tr> : null}
        </tbody></table></div>
    {pages > 1 ? <nav aria-label="Table pages" className="mt-3 flex items-center justify-between text-sm">
      <button className="btn-secondary" disabled={safePage === 0} onClick={() => setPage(safePage - 1)}>Previous</button>
      <span className="text-slate-500">Page {safePage + 1} of {pages}</span>
      <button className="btn-secondary" disabled={safePage >= pages - 1} onClick={() => setPage(safePage + 1)}>Next</button></nav> : null}
  </div>;
}

// Auto columns from row keys, hiding noisy fields.
const HIDDEN = new Set(["password", "password_hash", "refresh_token", "access_token", "embedding", "raw", "metadata_json"]);
export function autoColumns(rows: Json[], max = 6): Column[] {
  const keys: string[] = [];
  for (const row of rows.slice(0, 25)) for (const k of Object.keys(row)) {
    if (!HIDDEN.has(k) && !keys.includes(k) && !isRecord(row[k])) keys.push(k);
  }
  const preferred = ["id", "reference", "claim_number", "policy_number", "name", "title", "full_name", "email", "status", "type", "risk_level", "amount", "created_at", "updated_at"];
  keys.sort((a, b) => {
    const ia = preferred.indexOf(a); const ib = preferred.indexOf(b);
    return (ia === -1 ? 99 : ia) - (ib === -1 ? 99 : ib);
  });
  return keys.slice(0, max).map((k) => ({
    key: k, label: titleCase(k),
    render: (row: Json) => {
      const v = row[k];
      if (/status|risk|severity|priority|state/.test(k)) return <StatusBadge value={v} />;
      if (/amount|premium|value|cost|balance|settlement/.test(k) && num(v) !== null) return fmtMoney(v);
      if (/_at$|date/.test(k) && typeof v === "string") return fmtDate(v);
      return str(v);
    },
  }));
}

export function RecordList({ path, columns, rowHref, emptyTitle }: {
  path: string; columns?: Column[]; rowHref?: (row: Json) => string | null; emptyTitle?: string;
}) {
  const state = useApi(path);
  return <ApiGate state={state} emptyTitle={emptyTitle}>{(data) => {
    const rows = extractList(data);
    if (!rows.length) {
      const rec = extractRecord(data);
      if (Object.keys(rec).length) return <KeyValueGrid record={rec} />;
      return <EmptyState title={emptyTitle || "No records"} body="The API returned no records for this view." />;
    }
    return <DataTable rows={rows} columns={columns || autoColumns(rows)} rowHref={rowHref} emptyTitle={emptyTitle} />;
  }}</ApiGate>;
}

export function KeyValueGrid({ record, exclude = [] }: { record: Json; exclude?: string[] }) {
  const entries = Object.entries(record).filter(([k, v]) => !HIDDEN.has(k) && !exclude.includes(k) && !Array.isArray(v));
  if (!entries.length) return <EmptyState title="No details" body="No detail fields were returned." />;
  return <dl className="grid gap-x-6 gap-y-3 sm:grid-cols-2">
    {entries.map(([k, v]) => <div key={k} className="border-b border-slate-100 pb-2">
      <dt className="text-xs font-semibold uppercase tracking-wide text-slate-500">{titleCase(k)}</dt>
      <dd className="mt-0.5 break-words text-sm text-slate-800">
        {/status|risk|severity/.test(k) ? <StatusBadge value={v} />
          : isRecord(v) ? str(v)
          : /_at$/.test(k) && typeof v === "string" ? fmtDate(v)
          : /amount|premium|value|cost|balance/.test(k) && num(v) !== null ? fmtMoney(v)
          : str(v)}</dd></div>)}
  </dl>;
}

// ---------- timeline / evidence / confidence / approvals ----------
export function Timeline({ items }: { items: Json[] }) {
  if (!items.length) return <EmptyState title="No timeline events" body="Events will appear here as the case progresses." />;
  return <ol className="relative space-y-4 border-l-2 border-slate-200 pl-5">
    {items.map((it, i) => <li key={str(it.id ?? i)} className="relative">
      <span aria-hidden className="absolute -left-[27px] top-1 h-3 w-3 rounded-full bg-teal-700 ring-4 ring-white" />
      <p className="text-sm font-medium text-slate-800">{pick(it, ["title", "event", "action", "status", "type"], "Event")}</p>
      <p className="text-xs text-slate-500">{pick(it, ["created_at", "timestamp", "date", "occurred_at"], "") !== "-" ? fmtDate(pick(it, ["created_at", "timestamp", "date", "occurred_at"])) : ""}{it.actor || it.created_by ? ` by ${str(it.actor ?? it.created_by)}` : ""}</p>
      {it.description || it.detail || it.notes ? <p className="mt-0.5 text-sm text-slate-600">{str(it.description ?? it.detail ?? it.notes)}</p> : null}
    </li>)}
  </ol>;
}

export function ConfidenceIndicator({ value, label = "Confidence" }: { value: unknown; label?: string }) {
  const n = num(value);
  if (n === null) return <p className="text-sm text-slate-500">{label}: not provided</p>;
  const pct = Math.round((n <= 1 ? n * 100 : n));
  const colour = pct >= 80 ? "bg-emerald-600" : pct >= 55 ? "bg-amber-500" : "bg-red-500";
  return <div>
    <div className="flex justify-between text-xs"><span className="font-medium text-slate-600">{label}</span><span className="font-semibold text-slate-800">{pct}%</span></div>
    <div className="mt-1 h-2 rounded-full bg-slate-200" role="meter" aria-label={`${label} ${pct} percent`} aria-valuenow={pct} aria-valuemin={0} aria-valuemax={100}>
      <div className={`h-2 rounded-full ${colour}`} style={{ width: `${Math.min(100, Math.max(0, pct))}%` }} /></div>
    <p className="mt-1 text-xs text-slate-500">AI output is a recommendation. A human makes the final decision.</p>
  </div>;
}

export function EvidencePanel({ title = "Evidence and citations", items }: { title?: string; items: unknown }) {
  const list: Json[] = Array.isArray(items) ? items.filter(isRecord) : isRecord(items) ? [items] : [];
  const strings: string[] = Array.isArray(items) ? items.filter((x): x is string => typeof x === "string") : [];
  return <div className="rounded-lg border border-teal-100 bg-teal2-50 p-4">
    <h3 className="text-sm font-semibold text-navy-900">{title}</h3>
    {!list.length && !strings.length ? <p className="mt-1 text-sm text-slate-600">No citations were returned with this analysis. Treat uncited output with extra caution and verify against source documents.</p> : null}
    <ul className="mt-2 space-y-2 text-sm text-slate-700">
      {strings.map((s, i) => <li key={i} className="rounded bg-white p-2 ring-1 ring-slate-200">{s}</li>)}
      {list.map((c, i) => <li key={str(c.id ?? i)} className="rounded bg-white p-2 ring-1 ring-slate-200">
        <span className="font-medium">{pick(c, ["source", "document", "title", "reference"], `Source ${i + 1}`)}</span>
        {c.page || c.section ? <span className="text-slate-500"> ({str(c.page ?? c.section)})</span> : null}
        {c.excerpt || c.text || c.quote ? <span className="mt-0.5 block text-slate-600">{str(c.excerpt ?? c.text ?? c.quote)}</span> : null}
        {c.score !== undefined ? <span className="mt-0.5 block text-xs text-slate-500">Relevance: {str(c.score)}</span> : null}
      </li>)}
    </ul></div>;
}

export function ApprovalControls({ onDecision, busy, disabled }: {
  onDecision: (decision: string, note: string) => void; busy?: boolean; disabled?: boolean;
}) {
  const [note, setNote] = useState("");
  const actions: Array<[string, string, string]> = [
    ["approve", "Approve", "btn-primary"], ["reject", "Reject", "btn-danger"],
    ["modify", "Modify", "btn-secondary"], ["request_info", "Request information", "btn-secondary"],
    ["escalate", "Escalate", "btn-secondary"],
  ];
  return <div>
    <label htmlFor="approval-note" className="mb-1 block text-sm font-medium text-slate-700">Decision note (recorded in the audit trail)</label>
    <textarea id="approval-note" value={note} onChange={(e) => setNote(e.target.value)} rows={3} className="input"
      placeholder="Explain the basis for your decision..." />
    <div className="mt-3 flex flex-wrap gap-2">
      {actions.map(([key, label, cls]) => <button key={key} type="button" disabled={busy || disabled}
        onClick={() => onDecision(key, note)} className={cls}>{busy ? "Working..." : label}</button>)}
    </div>
    <p className="mt-2 text-xs text-slate-500">AI recommends, humans decide. Your decision and note are written to the audit log.</p>
  </div>;
}

// ---------- charts (lightweight SVG, data-driven only) ----------
export interface ChartPoint { label: string; value: number; }
export function pointsFrom(rows: Json[], labelKeys: string[], valueKeys: string[]): ChartPoint[] {
  return rows.map((r) => ({ label: pick(r, labelKeys, ""), value: num(pick(r, valueKeys, "")) ?? 0 }))
    .filter((p) => p.label && p.label !== "-");
}
export function BarChart({ data, title }: { data: ChartPoint[]; title?: string }) {
  if (!data.length) return <EmptyState title="No chart data" body="The API returned no series for this chart." />;
  const max = Math.max(...data.map((d) => d.value), 1);
  return <figure>{title ? <figcaption className="mb-2 text-sm font-medium text-slate-700">{title}</figcaption> : null}
    <div className="flex h-44 items-end gap-2" role="img" aria-label={title || "Bar chart"}>
      {data.slice(0, 14).map((d, i) => <div key={i} className="flex flex-1 flex-col items-center gap-1">
        <span className="text-xs font-medium text-slate-600">{d.value}</span>
        <div className="w-full rounded-t bg-teal-700" style={{ height: `${Math.max(3, (d.value / max) * 120)}px` }} />
        <span className="max-w-full truncate text-[11px] text-slate-500" title={d.label}>{d.label}</span></div>)}
    </div></figure>;
}
export function LineChart({ data, title }: { data: ChartPoint[]; title?: string }) {
  if (data.length < 2) return <BarChart data={data} title={title} />;
  const max = Math.max(...data.map((d) => d.value), 1);
  const pts = data.slice(0, 30).map((d, i, arr) => `${(i / (arr.length - 1)) * 560 + 20},${150 - (d.value / max) * 120}`).join(" ");
  return <figure>{title ? <figcaption className="mb-2 text-sm font-medium text-slate-700">{title}</figcaption> : null}
    <svg viewBox="0 0 600 170" className="w-full" role="img" aria-label={title || "Line chart"}>
      <line x1="20" y1="150" x2="580" y2="150" stroke="#cbd5e1" />
      <polyline points={pts} fill="none" stroke="#0e7c7b" strokeWidth="2.5" />
      {data.slice(0, 30).map((d, i, arr) => <circle key={i} cx={(i / (arr.length - 1)) * 560 + 20} cy={150 - (d.value / max) * 120} r="3" fill="#0b1f3a" />)}
    </svg>
    <div className="flex justify-between text-[11px] text-slate-500"><span>{data[0].label}</span><span>{data[data.length - 1].label}</span></div></figure>;
}
const DONUT_COLOURS = ["#0b1f3a", "#0e7c7b", "#f59e0b", "#64748b", "#dc2626", "#7c3aed", "#0891b2", "#65a30d"];
export function DonutChart({ data, title }: { data: ChartPoint[]; title?: string }) {
  const total = data.reduce((s, d) => s + d.value, 0);
  if (!data.length || total <= 0) return <EmptyState title="No chart data" body="The API returned no series for this chart." />;
  let acc = 0;
  const segments = data.slice(0, 8).map((d, i) => {
    const frac = d.value / total; const start = acc; acc += frac;
    return { ...d, colour: DONUT_COLOURS[i % DONUT_COLOURS.length], dash: `${frac * 251.3} 251.3`, offset: -start * 251.3 };
  });
  return <figure className="flex flex-wrap items-center gap-5">
    <svg viewBox="0 0 100 100" className="h-36 w-36 -rotate-90" role="img" aria-label={title || "Donut chart"}>
      {segments.map((s, i) => <circle key={i} cx="50" cy="50" r="40" fill="none" stroke={s.colour} strokeWidth="16"
        strokeDasharray={s.dash} strokeDashoffset={s.offset} />)}
    </svg>
    <figcaption><p className="mb-2 text-sm font-medium text-slate-700">{title}</p>
      <ul className="space-y-1 text-sm text-slate-600">{segments.map((s, i) =>
        <li key={i}><span aria-hidden className="mr-2 inline-block h-3 w-3 rounded-sm" style={{ background: s.colour }} />{s.label}: <strong>{s.value}</strong></li>)}</ul>
    </figcaption></figure>;
}

// Dashboard stat extraction: render numeric fields from an API object.
// No invented numbers: if the API is down the caller shows ErrorState.
const STAT_SKIP = /id|year|limit|offset|page|total_pages|hash|version/i;
export function StatGrid({ record, max = 8, hrefs = {} }: { record: Json; max?: number; hrefs?: Record<string, string> }) {
  const flat: Array<[string, number]> = [];
  const walk = (obj: Json, prefix: string) => {
    for (const [k, v] of Object.entries(obj)) {
      if (STAT_SKIP.test(k)) continue;
      if (typeof v === "number") flat.push([prefix ? `${prefix} ${k}` : k, v]);
      else if (isRecord(v) && flat.length < max) walk(v, k);
    }
  };
  walk(record, "");
  if (!flat.length) return <EmptyState title="No summary metrics" body="The API responded but returned no numeric summary fields." />;
  return <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
    {flat.slice(0, max).map(([k, v]) => <StatCard key={k} label={titleCase(k)} value={v.toLocaleString("en-GB")} href={hrefs[k]} />)}
  </div>;
}

export function Tabs({ tabs, active, onChange }: { tabs: string[]; active: string; onChange: (t: string) => void }) {
  return <div role="tablist" aria-label="Sections" className="mb-5 flex flex-wrap gap-1 border-b border-slate-200">
    {tabs.map((t) => <button key={t} role="tab" aria-selected={active === t} onClick={() => onChange(t)}
      className={`rounded-t-lg px-3.5 py-2 text-sm font-medium focus:outline-none focus:ring-2 focus:ring-teal-600 ${active === t ? "bg-navy-900 text-white" : "text-slate-600 hover:bg-slate-100"}`}>{t}</button>)}
  </div>;
}
