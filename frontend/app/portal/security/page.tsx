"use client";
import React, { useState } from "react";
import Link from "next/link";
import { ApiGate, Card, Field, KeyValueGrid, PageHeader, RecordList, useApi } from "@/components/ui";
import { apiFetch } from "@/lib/api";
import { extractRecord, pick, str } from "@/lib/types";

export default function Page() {
  const me = useApi("/auth/me");
  const [code, setCode] = useState("");
  const [secret, setSecret] = useState("");
  const [notice, setNotice] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function startMfa() {
    setBusy(true); setError(""); setNotice("");
    try {
      const res = extractRecord(await apiFetch("/auth/mfa/setup", { method: "POST", body: {} }));
      setSecret(pick(res, ["secret", "totp_secret", "otpauth_url", "provisioning_uri"], ""));
      setNotice("Scan or enter the setup key in your authenticator app, then confirm with a 6 digit code.");
    } catch (err) { setError(err instanceof Error ? err.message : "MFA setup could not be started."); }
    finally { setBusy(false); }
  }
  async function confirmMfa(e: React.FormEvent) {
    e.preventDefault();
    if (!/^\d{6}$/.test(code)) { setError("Enter the 6 digit code from your authenticator app."); return; }
    setBusy(true); setError(""); setNotice("");
    try {
      await apiFetch("/auth/mfa/confirm", { method: "POST", body: { code } });
      setNotice("Multi-factor authentication is now enabled on your account."); setSecret(""); setCode(""); me.reload();
    } catch (err) { setError(err instanceof Error ? err.message : "Confirmation failed."); }
    finally { setBusy(false); }
  }
  async function revokeSessions() {
    setBusy(true); setError(""); setNotice("");
    try {
      await apiFetch("/auth/sessions/revoke-all", { method: "POST", body: {} });
      setNotice("Other sessions have been revoked. Sign in again on those devices.");
    } catch (err) { setError(err instanceof Error ? err.message : "Session revocation failed."); }
    finally { setBusy(false); }
  }

  return <div>
    <PageHeader title="Account security" description="Multi-factor authentication, active sessions and password recovery." />
    {notice ? <p role="status" className="mb-4 rounded-lg bg-emerald-50 p-3 text-sm text-emerald-900 ring-1 ring-emerald-200">{notice}</p> : null}
    {error ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{error}</p> : null}
    <div className="grid gap-6 lg:grid-cols-2">
      <Card title="Multi-factor authentication">
        <ApiGate state={me}>{(data) => {
          const rec = extractRecord(data);
          const user = (rec.user && typeof rec.user === "object" ? rec.user : rec) as Record<string, unknown>;
          const enabled = user.mfa_enabled ?? user.mfa ?? user.totp_enabled;
          return <div className="space-y-4">
            <p className="text-sm text-slate-700">Status: <strong>{enabled === undefined ? "not reported by the API" : str(enabled)}</strong></p>
            <KeyValueGrid record={{ email: user.email, role: user.role, mfa_enabled: enabled }} />
            {!secret ? <button type="button" disabled={busy} onClick={startMfa} className="btn-primary">
              {busy ? "Working..." : "Set up authenticator app"}</button>
            : <form onSubmit={confirmMfa} className="space-y-3">
              <p className="break-all rounded-lg bg-slate-50 p-3 font-mono text-xs ring-1 ring-slate-200">{secret}</p>
              <Field label="Confirmation code">
                <input className="input text-center text-lg tracking-[0.4em]" inputMode="numeric" maxLength={6}
                  value={code} onChange={(e) => setCode(e.target.value.replace(/\D/g, ""))} /></Field>
              <button type="submit" disabled={busy} className="btn-primary">{busy ? "Confirming..." : "Confirm and enable MFA"}</button>
            </form>}
          </div>;
        }}</ApiGate>
      </Card>
      <div className="space-y-6">
        <Card title="Sessions">
          <RecordList path="/auth/sessions" emptyTitle="No session records" />
          <button type="button" disabled={busy} onClick={revokeSessions} className="btn-secondary mt-4">Revoke other sessions</button>
        </Card>
        <Card title="Password">
          <p className="text-sm text-slate-600">Reset your password by email link. Use a unique password you do not use anywhere else.</p>
          <Link href="/forgot-password" className="btn-secondary mt-3 inline-block">Reset password</Link>
        </Card>
      </div>
    </div>
  </div>;
}
