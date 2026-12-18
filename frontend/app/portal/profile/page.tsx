"use client";
import React, { useEffect, useState } from "react";
import { ApiGate, Card, Field, KeyValueGrid, PageHeader, useApi } from "@/components/ui";
import { apiFetch } from "@/lib/api";
import { extractRecord, pick } from "@/lib/types";

export default function Page() {
  const state = useApi("/auth/me");
  const [fullName, setFullName] = useState("");
  const [phone, setPhone] = useState("");
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  useEffect(() => {
    if (state.data) {
      const rec = extractRecord(state.data);
      const user = (rec.user && typeof rec.user === "object" ? rec.user : rec) as Record<string, unknown>;
      setFullName(pick(user, ["full_name", "name"], ""));
      setPhone(pick(user, ["phone"], ""));
    }
  }, [state.data]);
  async function save(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true); setError(""); setNotice("");
    try {
      await apiFetch("/auth/me", { method: "PATCH", body: { full_name: fullName.trim(), phone: phone.trim() || undefined } });
      setNotice("Profile updated."); state.reload();
    } catch (err) { setError(err instanceof Error ? err.message : "Update failed."); }
    finally { setBusy(false); }
  }
  return <div>
    <PageHeader title="Profile" description="Your account details. Address and identity changes may need verification, message us if anything is wrong." />
    {notice ? <p role="status" className="mb-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-900 ring-1 ring-emerald-200">{notice}</p> : null}
    {error ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{error}</p> : null}
    <ApiGate state={state}>{(data) => {
      const rec = extractRecord(data);
      const user = (rec.user && typeof rec.user === "object" ? rec.user : rec) as Record<string, unknown>;
      return <div className="grid gap-6 lg:grid-cols-2">
        <Card title="Account record"><KeyValueGrid record={user} /></Card>
        <Card title="Update contact details">
          <form onSubmit={save} className="space-y-3">
            <Field label="Full name"><input className="input" autoComplete="name" value={fullName} onChange={(e) => setFullName(e.target.value)} /></Field>
            <Field label="Phone"><input className="input" type="tel" autoComplete="tel" value={phone} onChange={(e) => setPhone(e.target.value)} /></Field>
            <button type="submit" disabled={busy} className="btn-primary">{busy ? "Saving..." : "Save changes"}</button>
          </form>
        </Card>
      </div>;
    }}</ApiGate>
  </div>;
}
