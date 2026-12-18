"use client";
import React, { useState } from "react";
import { ApiGate, Card, EmptyState, Field, PageHeader, useApi } from "@/components/ui";
import { apiFetch } from "@/lib/api";
import { extractList, fmtDateTime, pick, str } from "@/lib/types";

export default function Page() {
  const state = useApi("/communications/messages");
  const [subject, setSubject] = useState("");
  const [body, setBody] = useState("");
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  async function send(e: React.FormEvent) {
    e.preventDefault();
    if (body.trim().length < 2) { setError("Write a message first."); return; }
    setBusy(true); setError(""); setNotice("");
    try {
      await apiFetch("/communications/messages", { method: "POST", body: { subject: subject.trim() || "General enquiry", body: body.trim() } });
      setSubject(""); setBody(""); setNotice("Message sent. Replies appear here and in Notifications.");
      state.reload();
    } catch (err) { setError(err instanceof Error ? err.message : "Message failed to send."); }
    finally { setBusy(false); }
  }
  return <div>
    <PageHeader title="Messages" description="Secure messages between you and our teams, kept on your account record." />
    {notice ? <p role="status" className="mb-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-900 ring-1 ring-emerald-200">{notice}</p> : null}
    {error ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{error}</p> : null}
    <div className="grid gap-6 lg:grid-cols-5">
      <Card title="Conversation" className="lg:col-span-3">
        <ApiGate state={state}>{(data) => {
          const rows = extractList(data);
          if (!rows.length) return <EmptyState title="No messages yet" body="Send your first message using the form. It will be attached to your account." />;
          return <ul className="space-y-3">{rows.map((m, i) =>
            <li key={str(m.id ?? i)} className="rounded-lg border border-slate-200 p-4">
              <p className="text-sm font-semibold text-navy-900">{pick(m, ["subject", "title"], "Message")}</p>
              <p className="text-xs text-slate-500">{pick(m, ["sender", "from", "sender_name"], "") !== "-" ? `${pick(m, ["sender", "from", "sender_name"])} - ` : ""}{fmtDateTime(pick(m, ["created_at", "sent_at"], ""))}</p>
              <p className="mt-1 whitespace-pre-wrap text-sm text-slate-700">{pick(m, ["body", "message", "content"], "")}</p>
            </li>)}</ul>;
        }}</ApiGate>
      </Card>
      <Card title="New message" className="lg:col-span-2">
        <form onSubmit={send} className="space-y-3">
          <Field label="Subject"><input className="input" value={subject} onChange={(e) => setSubject(e.target.value)} placeholder="What is this about?" /></Field>
          <Field label="Message"><textarea className="input" rows={6} value={body} onChange={(e) => setBody(e.target.value)} /></Field>
          <button type="submit" disabled={busy} className="btn-primary w-full">{busy ? "Sending..." : "Send message"}</button>
          <p className="text-xs text-slate-500">Do not include full card numbers or passwords. Staff will never ask for them.</p>
        </form>
      </Card>
    </div>
  </div>;
}
