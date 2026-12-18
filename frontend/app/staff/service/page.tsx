"use client";
import React, { useState } from "react";
import { Card, DataTable, EmptyState, EvidencePanel, Field, PageHeader, RecordList, Tabs, autoColumns } from "@/components/ui";
import { apiFetch } from "@/lib/api";
import { extractList, extractRecord, pick, str, type Json } from "@/lib/types";

interface ChatTurn { role: "user" | "assistant"; text: string; citations?: unknown; }

export default function Page() {
  const [tab, setTab] = useState("AI assistant");
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<Json[] | null>(null);
  const [knowledge, setKnowledge] = useState<Json[] | null>(null);
  const [chat, setChat] = useState<ChatTurn[]>([]);
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  async function searchCustomers(e: React.FormEvent) {
    e.preventDefault();
    if (!query.trim()) return;
    setBusy(true); setError("");
    try { setResults(extractList(await apiFetch(`/search?q=${encodeURIComponent(query.trim())}`))); }
    catch (err) { setError(err instanceof Error ? err.message : "Search failed."); }
    finally { setBusy(false); }
  }
  async function searchKnowledge(e: React.FormEvent) {
    e.preventDefault();
    if (!query.trim()) return;
    setBusy(true); setError("");
    try {
      const data = await apiFetch(`/ai/rag/search?q=${encodeURIComponent(query.trim())}`);
      const rows = extractList(data);
      setKnowledge(rows.length ? rows : [extractRecord(data)]);
    } catch (err) { setError(err instanceof Error ? err.message : "Knowledge search failed."); }
    finally { setBusy(false); }
  }
  async function sendChat(e: React.FormEvent) {
    e.preventDefault();
    const text = draft.trim();
    if (!text) return;
    setChat((c) => [...c, { role: "user", text }]);
    setDraft(""); setBusy(true); setError("");
    try {
      const res = extractRecord(await apiFetch("/ai/chat", {
        method: "POST",
        body: { message: text, messages: [...chat.map((t) => ({ role: t.role, content: t.text })), { role: "user", content: text }] },
      }));
      setChat((c) => [...c, { role: "assistant",
        text: pick(res, ["answer", "response", "message", "content"], "No answer was returned."),
        citations: res.citations ?? res.sources ?? res.evidence }]);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Assistant unavailable.");
      setChat((c) => [...c, { role: "assistant", text: "The assistant could not be reached. Use knowledge search or escalate to a supervisor; do not guess policy wording to a customer." }]);
    } finally { setBusy(false); }
  }

  return <div>
    <PageHeader title="Customer service" description="Customer search, support queue, an AI assistant that cites its sources, and knowledge search over policy and procedure documents." />
    {error ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{error}</p> : null}
    <Tabs tabs={["AI assistant", "Customer search", "Support queue", "Knowledge search"]} active={tab} onChange={setTab} />
    {tab === "AI assistant" && <Card title="AI assistant (cited answers only)">
      <div aria-live="polite" className="mb-4 max-h-[420px] space-y-3 overflow-y-auto">
        {!chat.length ? <EmptyState title="Ask about policy, process or a case"
          body="Answers should cite the documents they used. Verify anything customer-facing against the cited source before repeating it." /> : null}
        {chat.map((turn, i) => <div key={i} className={turn.role === "user" ? "ml-auto max-w-[85%]" : "mr-auto max-w-[85%]"}>
          <div className={`rounded-xl p-3 text-sm ${turn.role === "user" ? "bg-navy-900 text-white" : "bg-slate-100 text-slate-800"}`}>
            <p className="mb-1 text-xs font-semibold uppercase tracking-wide opacity-70">{turn.role === "user" ? "You" : "Assistant"}</p>
            <p className="whitespace-pre-wrap">{turn.text}</p></div>
          {turn.citations ? <div className="mt-2"><EvidencePanel items={turn.citations} /></div> : null}
        </div>)}
        {busy ? <p role="status" className="text-sm text-slate-500">Assistant is working...</p> : null}
      </div>
      <form onSubmit={sendChat} className="flex gap-2">
        <label htmlFor="chat-input" className="sr-only">Message the AI assistant</label>
        <input id="chat-input" className="input flex-1" value={draft} onChange={(e) => setDraft(e.target.value)}
          placeholder="Ask a question..." />
        <button type="submit" disabled={busy} className="btn-primary">Send</button>
      </form>
    </Card>}
    {tab === "Customer search" && <Card title="Find a customer, policy or claim">
      <form onSubmit={searchCustomers} role="search" className="mb-4 flex gap-2">
        <Field label="Search terms"><input className="input" value={query} onChange={(e) => setQuery(e.target.value)}
          placeholder="Name, email, policy or claim number" /></Field>
        <button type="submit" disabled={busy} className="btn-primary self-end">{busy ? "Searching..." : "Search"}</button>
      </form>
      {results === null ? <EmptyState title="Search to see results" body="Results come from the live search API across customers, policies and claims." />
        : results.length ? <DataTable rows={results} columns={autoColumns(results)} />
        : <EmptyState title="No matches" body="Try a policy number, claim number or email address." />}
      <h3 className="mb-3 mt-8 text-sm font-semibold text-navy-900">All customers</h3>
      <RecordList path="/customers" emptyTitle="No customers" />
    </Card>}
    {tab === "Support queue" && <Card title="Open support work">
      <RecordList path="/tasks" emptyTitle="No support tasks" />
      <h3 className="mb-3 mt-8 text-sm font-semibold text-navy-900">Recent customer messages</h3>
      <RecordList path="/communications/messages" emptyTitle="No messages" />
    </Card>}
    {tab === "Knowledge search" && <Card title="Search policy and procedure knowledge">
      <form onSubmit={searchKnowledge} role="search" className="mb-4 flex gap-2">
        <Field label="Knowledge query"><input className="input" value={query} onChange={(e) => setQuery(e.target.value)}
          placeholder="For example: escape of water excess" /></Field>
        <button type="submit" disabled={busy} className="btn-primary self-end">{busy ? "Searching..." : "Search knowledge"}</button>
      </form>
      {knowledge === null ? <EmptyState title="Search the knowledge base" body="Retrieval results show their source document and relevance so you can verify before advising a customer." />
        : knowledge.length ? <ul className="space-y-3">{knowledge.map((k, i) =>
            <li key={str(k.id ?? i)} className="rounded-lg border border-slate-200 p-4">
              <p className="text-sm font-semibold text-navy-900">{pick(k, ["source", "title", "document", "reference"], `Result ${i + 1}`)}</p>
              <p className="mt-1 text-sm text-slate-700">{pick(k, ["excerpt", "text", "content", "chunk"], "")}</p>
              {k.score !== undefined ? <p className="mt-1 text-xs text-slate-500">Relevance: {str(k.score)}</p> : null}
            </li>)}</ul>
        : <EmptyState title="No knowledge results" body="Try different terms, or escalate to a supervisor." />}
    </Card>}
  </div>;
}
