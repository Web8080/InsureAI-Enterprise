"use client";
import React, { Suspense, useState } from "react";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { AuthShell } from "@/components/auth";
import { Field } from "@/components/ui";
import { apiFetch } from "@/lib/api";

function ResetForm() {
  const params = useSearchParams();
  const router = useRouter();
  const token = params.get("token") || "";
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [formError, setFormError] = useState("");
  const [busy, setBusy] = useState(false);
  async function submit(e: React.FormEvent) {
    e.preventDefault();
    const errs: Record<string, string> = {};
    if (!token) errs.token = "This reset link is missing its token. Request a new link.";
    if (password.length < 10) errs.password = "Use at least 10 characters.";
    if (confirm !== password) errs.confirm = "Passwords do not match.";
    setErrors(errs);
    if (Object.keys(errs).length) return;
    setBusy(true); setFormError("");
    try {
      await apiFetch("/auth/reset-password", { method: "POST", auth: false, body: { token, password } });
      router.replace("/login");
    } catch (err) { setFormError(err instanceof Error ? err.message : "Reset failed. The link may have expired."); }
    finally { setBusy(false); }
  }
  return <form onSubmit={submit} noValidate className="space-y-4">
    {formError ? <p role="alert" className="rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{formError}</p> : null}
    {errors.token ? <p role="alert" className="rounded-lg bg-amber-50 p-3 text-sm text-amber-900 ring-1 ring-amber-200">{errors.token}</p> : null}
    <Field label="New password" error={errors.password}>
      <input className="input" type="password" autoComplete="new-password" value={password} aria-invalid={!!errors.password}
        onChange={(e) => setPassword(e.target.value)} /></Field>
    <Field label="Confirm new password" error={errors.confirm}>
      <input className="input" type="password" autoComplete="new-password" value={confirm} aria-invalid={!!errors.confirm}
        onChange={(e) => setConfirm(e.target.value)} /></Field>
    <button type="submit" disabled={busy} className="btn-primary w-full">{busy ? "Resetting..." : "Reset password"}</button>
    <p className="text-center text-sm"><Link href="/forgot-password" className="font-medium text-teal-800 underline-offset-2 hover:underline">Request a new reset link</Link></p>
  </form>;
}
export default function Page() {
  return <AuthShell title="Reset your password" subtitle="Choose a new password for your account.">
    <Suspense fallback={<p role="status" className="text-sm text-slate-500">Loading...</p>}><ResetForm /></Suspense>
  </AuthShell>;
}
