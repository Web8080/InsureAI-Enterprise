"use client";
import React, { useState } from "react";
import { useRouter } from "next/navigation";
import { AuthShell } from "@/components/auth";
import { Field } from "@/components/ui";
import { verifyMfa } from "@/lib/api";
import { str } from "@/lib/types";

export default function Page() {
  const router = useRouter();
  const [code, setCode] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (!/^\d{6}$/.test(code)) { setError("Enter the 6 digit code from your authenticator app."); return; }
    setBusy(true); setError("");
    try {
      const auth = await verifyMfa(code);
      router.replace(str(auth.user?.role, "").toLowerCase().includes("customer") ? "/portal" : "/staff");
    } catch (err) { setError(err instanceof Error ? err.message : "Verification failed."); }
    finally { setBusy(false); }
  }
  return <AuthShell title="Multi-factor authentication" subtitle="Enter the 6 digit code from your authenticator app.">
    <form onSubmit={submit} noValidate className="space-y-4">
      <Field label="Authentication code" error={error}>
        <input className="input text-center text-lg tracking-[0.4em]" inputMode="numeric" autoComplete="one-time-code"
          maxLength={6} value={code} aria-invalid={!!error} onChange={(e) => setCode(e.target.value.replace(/\D/g, ""))} /></Field>
      <button type="submit" disabled={busy} className="btn-primary w-full">{busy ? "Verifying..." : "Verify"}</button>
      <p className="text-xs text-slate-500">Lost your authenticator? Contact support through the contact page. Staff will never ask for your code.</p>
    </form>
  </AuthShell>;
}
