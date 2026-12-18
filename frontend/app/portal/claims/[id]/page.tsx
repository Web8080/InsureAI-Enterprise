"use client";
import React, { useState } from "react";
import Link from "next/link";
import { ApiGate, Card, Field, KeyValueGrid, PageHeader, RecordList, StatusBadge, Timeline, useApi } from "@/components/ui";
import { apiFetch } from "@/lib/api";
import { extractList, extractRecord, pick } from "@/lib/types";
import { ClaimTracker } from "@/components/claim";

export default function Page({ params }: { params: { id: string } }) {
  const id = encodeURIComponent(params.id);
  const claim = useApi(`/claims/${id}`);
  const timeline = useApi(`/claims/${id}/timeline`);
  const [message, setMessage] = useState("");
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function upload(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0];
    if (!file) return;
    setBusy(true); setError(""); setNotice("");
    try {
      const fd = new FormData(); fd.append("file", file);
      await apiFetch(`/claims/${id}/documents`, { method: "POST", formData: fd });
      setNotice(`Uploaded ${file.name}. Your handler can now see it on the claim file.`);
      claim.reload(); timeline.reload();
    } catch (err) { setError(err instanceof Error ? err.message : "Upload failed."); }
    finally { setBusy(false); e.target.value = ""; }
  }
  async function sendMessage(e: React.FormEvent) {
    e.preventDefault();
    if (message.trim().length < 2) { setError("Write a message first."); return; }
    setBusy(true); setError(""); setNotice("");
    try {
      await apiFetch("/communications/messages", { method: "POST", body: { claim_id: params.id, body: message.trim(), subject: `Claim ${params.id}` } });
      setMessage(""); setNotice("Message sent to your claims team and added to the claim file.");
      timeline.reload();
    } catch (err) { setError(err instanceof Error ? err.message : "Message failed to send."); }
    finally { setBusy(false); }
  }

  return <div>
    <PageHeader title="Claim details" description="Status, timeline, documents and messages for this claim."
      action={<Link href="/portal/claims" className="btn-secondary">All claims</Link>} />
    {notice ? <p role="status" className="mb-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-900 ring-1 ring-emerald-200">{notice}</p> : null}
    {error ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{error}</p> : null}
    <ApiGate state={claim}>{(data) => {
      const rec = extractRecord(data);
      const status = pick(rec, ["status", "stage"], "Submitted");
      const nextAction = pick(rec, ["next_action", "next_step"], "");
      return <div className="space-y-6">
        <Card title={pick(rec, ["claim_number", "reference"], `Claim ${params.id}`)}
          action={<StatusBadge value={status} />}>
          <ClaimTracker status={status} />
          {nextAction && nextAction !== "-" ? <p className="mt-4 rounded-lg bg-amber-50 p-3 text-sm text-amber-900 ring-1 ring-amber-200">
            <strong>Your next action:</strong> {nextAction}</p>
            : <p className="mt-4 text-sm text-slate-600">No action is needed from you right now. We will message you here if that changes.</p>}
          <div className="mt-5"><KeyValueGrid record={rec} /></div>
        </Card>
        <div className="grid gap-6 lg:grid-cols-2">
          <Card title="Timeline">
            <ApiGate state={timeline}>{(t) => <Timeline items={extractList(t)} />}</ApiGate>
          </Card>
          <div className="space-y-6">
            <Card title="Evidence and documents">
              <RecordList path={`/documents?claim_id=${id}`} emptyTitle="No documents yet" />
              <div className="mt-4">
                <Field label="Upload evidence" hint="Photos, reports, receipts or correspondence. Files go straight to your claim file.">
                  <input type="file" className="input" disabled={busy} onChange={upload} aria-label="Upload evidence file" />
                </Field>
              </div>
            </Card>
            <Card title="Message your claims team">
              <form onSubmit={sendMessage} className="space-y-3">
                <Field label="Message">
                  <textarea className="input" rows={4} value={message} onChange={(e) => setMessage(e.target.value)}
                    placeholder="Ask a question or add information about this claim..." /></Field>
                <button type="submit" disabled={busy} className="btn-primary">{busy ? "Working..." : "Send message"}</button>
              </form>
            </Card>
          </div>
        </div>
      </div>;
    }}</ApiGate>
  </div>;
}
