"use client";
import React, { useState } from "react";
import Link from "next/link";
import { AuthShell } from "@/components/auth";
import { Field } from "@/components/ui";
import { apiFetch } from "@/lib/api";

export default function Page() {
  const [email, setEmail] = useState("");
  const [error, setError] = useState("");
  const [done, setDone] = useState(false);
  const [busy, setBusy] = useState(false);
  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { setError("Enter a valid email address."); return; }
    setError(""); setBusy(true);
    try { await apiFetch("/auth/forgot-password", { method: "POST", auth: false, body: { email: email.trim() } }); }
    catch { /* Generic response either way, to avoid revealing which emails exist. */ }
    setBusy(false); setDone(true);
  }
  return <AuthShell title="Forgot your password?" subtitle="We will email a reset link if an account exists for that address.">
    {done ? <div role="status" className="rounded-lg bg-emerald-50 p-4 text-sm text-emerald-900 ring-1 ring-emerald-200">
      <p className="font-semibold">Check your inbox</p>
      <p className="mt-1">If an account exists for {email}, a password reset link is on its way. The link expires after a short time. In this demo, seeded accounts use the password shown on the sign-in page.</p>
      <Link href="/login" className="btn-primary mt-4 inline-block">Back to sign in</Link></div>
    : <form onSubmit={submit} noValidate className="space-y-4">
      <Field label="Email address" error={error}>
        <input className="input" type="email" autoComplete="email" value={email} aria-invalid={!!error}
          onChange={(e) => setEmail(e.target.value)} /></Field>
      <button type="submit" disabled={busy} className="btn-primary w-full">{busy ? "Sending..." : "Send reset link"}</button>
      <p className="text-center text-sm"><Link href="/login" className="font-medium text-teal-800 underline-offset-2 hover:underline">Back to sign in</Link></p>
    </form>}
  </AuthShell>;
}
