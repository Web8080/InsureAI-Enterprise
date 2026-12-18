"use client";
import React, { Suspense, useState } from "react";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { apiFetch, login, storeSession, verifyMfa } from "@/lib/api";
import { DEMO_PASSWORD, DEMO_USERS, str, type AuthResponse } from "@/lib/types";
import { Field } from "./ui";
import { Logo } from "./shell";

export function AuthShell({ title, subtitle, children }: { title: string; subtitle: string; children: React.ReactNode }) {
  return <div className="flex min-h-screen flex-col bg-slate-50">
    <a href="#main" className="skip-link">Skip to main content</a>
    <header className="border-b border-slate-200 bg-white px-4 py-3 sm:px-6">
      <Link href="/" aria-label="InsureAI Enterprise home"><Logo /></Link></header>
    <main id="main" className="mx-auto w-full max-w-md flex-1 px-4 py-10">
      <h1 className="text-2xl font-bold text-navy-900">{title}</h1>
      <p className="mt-1 text-sm text-slate-600">{subtitle}</p>
      <div className="mt-6 rounded-xl border border-slate-200 bg-white p-6 shadow-sm">{children}</div>
      <p className="mt-4 text-center text-xs text-slate-500">Synthetic demonstration environment. Do not use a real password.</p>
    </main></div>;
}

function LoginFormInner({ variant }: { variant: "customer" | "staff" }) {
  const router = useRouter();
  const params = useSearchParams();
  const next = params.get("next") || "";
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [formError, setFormError] = useState("");
  const [busy, setBusy] = useState(false);
  const [mfa, setMfa] = useState<{ challenge?: string } | null>(null);
  const [code, setCode] = useState("");

  function destination(role: string): string {
    if (next.startsWith("/")) return next;
    return role.toLowerCase().includes("customer") ? "/portal" : "/staff";
  }
  async function doLogin(em: string, pw: string) {
    setBusy(true); setFormError("");
    try {
      const auth = await login(em, pw);
      if (auth.mfa_required) { setMfa({ challenge: str(auth.challenge_id ?? auth.mfa_token, "") || undefined }); return; }
      router.replace(destination(str(auth.user?.role, variant === "staff" ? "staff" : "customer")));
    } catch (e) {
      const msg = e instanceof Error ? e.message : "Sign-in failed.";
      if (/lock/i.test(msg)) router.replace("/account-locked");
      else setFormError(msg);
    } finally { setBusy(false); }
  }
  function submit(e: React.FormEvent) {
    e.preventDefault();
    const errs: Record<string, string> = {};
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) errs.email = "Enter a valid email address.";
    if (!password) errs.password = "Enter your password.";
    setErrors(errs);
    if (!Object.keys(errs).length) void doLogin(email.trim(), password);
  }
  async function submitMfa(e: React.FormEvent) {
    e.preventDefault();
    if (!/^\d{6}$/.test(code.trim())) { setErrors({ code: "Enter the 6 digit code from your authenticator app." }); return; }
    setBusy(true); setFormError("");
    try {
      const auth = await verifyMfa(code.trim(), mfa?.challenge);
      router.replace(destination(str(auth.user?.role, variant === "staff" ? "staff" : "customer")));
    } catch (err) { setFormError(err instanceof Error ? err.message : "Code verification failed."); }
    finally { setBusy(false); }
  }

  if (mfa) return <form onSubmit={submitMfa} noValidate className="space-y-4">
    <div className="rounded-lg bg-teal2-50 p-4 text-sm text-slate-700 ring-1 ring-teal-100">
      <p className="font-semibold text-navy-900">Multi-factor authentication</p>
      <p className="mt-1">Enter the 6 digit code from your authenticator app to finish signing in.</p></div>
    {formError ? <p role="alert" className="rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{formError}</p> : null}
    <Field label="Authentication code" error={errors.code}>
      <input className="input text-center text-lg tracking-[0.4em]" inputMode="numeric" autoComplete="one-time-code"
        maxLength={6} value={code} aria-invalid={!!errors.code} onChange={(e) => setCode(e.target.value.replace(/\D/g, ""))} /></Field>
    <button type="submit" disabled={busy} className="btn-primary w-full">{busy ? "Verifying..." : "Verify and sign in"}</button>
    <button type="button" className="btn-secondary w-full" onClick={() => setMfa(null)}>Back to sign in</button>
  </form>;

  const demo = variant === "staff" ? DEMO_USERS.filter((u) => !u.startsWith("customer")) : ["customer@example.test"];
  return <div>
    <form onSubmit={submit} noValidate className="space-y-4">
      {formError ? <p role="alert" className="rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{formError}</p> : null}
      <Field label="Email address" error={errors.email}>
        <input className="input" type="email" autoComplete="email" value={email} aria-invalid={!!errors.email}
          onChange={(e) => setEmail(e.target.value)} placeholder="you@example.test" /></Field>
      <Field label="Password" error={errors.password}>
        <input className="input" type="password" autoComplete="current-password" value={password} aria-invalid={!!errors.password}
          onChange={(e) => setPassword(e.target.value)} /></Field>
      <div className="flex items-center justify-between text-sm">
        <Link href="/forgot-password" className="font-medium text-teal-800 underline-offset-2 hover:underline">Forgot password?</Link>
        {variant === "customer"
          ? <Link href="/signup" className="font-medium text-teal-800 underline-offset-2 hover:underline">Create account</Link>
          : <Link href="/login" className="font-medium text-teal-800 underline-offset-2 hover:underline">Customer sign in</Link>}
      </div>
      <button type="submit" disabled={busy} className="btn-primary w-full">{busy ? "Signing in..." : "Sign in"}</button>
    </form>
    <div className="mt-6 rounded-lg border border-dashed border-slate-300 bg-slate-50 p-4">
      <p className="text-sm font-semibold text-navy-900">Demo credentials (synthetic)</p>
      <p className="mt-1 text-xs text-slate-600">Seeded accounts for this demonstration. Password for all: <code className="rounded bg-white px-1 py-0.5 ring-1 ring-slate-200">{DEMO_PASSWORD}</code></p>
      <ul className="mt-3 space-y-1.5">
        {demo.map((u) => <li key={u}><button type="button" disabled={busy}
          onClick={() => { setEmail(u); setPassword(DEMO_PASSWORD); void doLogin(u, DEMO_PASSWORD); }}
          className="w-full rounded-lg bg-white px-3 py-2 text-left text-sm text-slate-700 ring-1 ring-slate-200 hover:ring-teal-600 focus:outline-none focus:ring-2 focus:ring-teal-600">
          Sign in as <span className="font-medium text-navy-900">{u}</span></button></li>)}
      </ul>
      <p className="mt-2 text-xs text-slate-500">If the API is not running, sign-in will report that clearly rather than pretending to succeed.</p>
    </div>
  </div>;
}

export function LoginPage({ variant }: { variant: "customer" | "staff" }) {
  return <AuthShell
    title={variant === "staff" ? "Staff sign in" : "Customer sign in"}
    subtitle={variant === "staff"
      ? "Authorised staff only. Access is role-based and every consequential action is audited."
      : "Sign in to manage policies, track claims, make payments and message us securely."}>
    <Suspense fallback={<p role="status" className="text-sm text-slate-500">Loading sign-in form...</p>}>
      <LoginFormInner variant={variant} />
    </Suspense>
  </AuthShell>;
}

// ---------- signup ----------
const STEPS = ["Account", "Personal information", "Address", "Consent and review"];
export function SignupForm() {
  const router = useRouter();
  const [step, setStep] = useState(0);
  const [busy, setBusy] = useState(false);
  const [formError, setFormError] = useState("");
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [f, setF] = useState({ email: "", password: "", confirm: "", full_name: "", date_of_birth: "", phone: "",
    address_line1: "", city: "", postcode: "", country: "United Kingdom", consent_terms: false, consent_privacy: false, marketing: false });
  const set = (k: string, v: string | boolean) => setF((prev) => ({ ...prev, [k]: v }));

  function validate(s: number): boolean {
    const errs: Record<string, string> = {};
    if (s === 0) {
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(f.email)) errs.email = "Enter a valid email address.";
      if (f.password.length < 10) errs.password = "Use at least 10 characters.";
      if (f.confirm !== f.password) errs.confirm = "Passwords do not match.";
    }
    if (s === 1) {
      if (f.full_name.trim().length < 2) errs.full_name = "Enter your full name.";
      if (!f.date_of_birth) errs.date_of_birth = "Enter your date of birth.";
      else if (new Date(f.date_of_birth) > new Date()) errs.date_of_birth = "Date of birth cannot be in the future.";
      if (f.phone && !/^[+0-9 ()-]{7,20}$/.test(f.phone)) errs.phone = "Enter a valid phone number.";
    }
    if (s === 2) {
      if (!f.address_line1.trim()) errs.address_line1 = "Enter your address.";
      if (!f.city.trim()) errs.city = "Enter your town or city.";
      if (!f.postcode.trim()) errs.postcode = "Enter your postcode.";
    }
    if (s === 3) {
      if (!f.consent_terms) errs.consent_terms = "You must accept the terms to create an account.";
      if (!f.consent_privacy) errs.consent_privacy = "You must acknowledge the privacy notice.";
    }
    setErrors(errs);
    return !Object.keys(errs).length;
  }
  async function submit(e: React.FormEvent) {
    e.preventDefault();
    if (!validate(3)) return;
    setBusy(true); setFormError("");
    try {
      const res = await apiFetch<AuthResponse>("/auth/register", {
        method: "POST", auth: false,
        body: { email: f.email.trim(), password: f.password, full_name: f.full_name.trim(),
          date_of_birth: f.date_of_birth, phone: f.phone || undefined,
          address: { line1: f.address_line1, city: f.city, postcode: f.postcode, country: f.country },
          consent_terms: f.consent_terms, consent_privacy: f.consent_privacy, marketing_opt_in: f.marketing },
      });
      if (res && res.access_token) { storeSession(res); router.replace("/portal"); }
      else {
        try { await login(f.email.trim(), f.password); router.replace("/portal"); }
        catch { router.replace("/login"); }
      }
    } catch (err) { setFormError(err instanceof Error ? err.message : "Registration failed."); }
    finally { setBusy(false); }
  }
  const input = (k: keyof typeof f, props: React.InputHTMLAttributes<HTMLInputElement> = {}) =>
    <input className="input" value={String(f[k])} aria-invalid={!!errors[k]} {...props}
      onChange={(e) => set(k, e.target.value)} />;

  return <form onSubmit={submit} noValidate>
    <ol aria-label="Sign-up progress" className="mb-6 flex flex-wrap gap-2">
      {STEPS.map((s, i) => <li key={s} aria-current={i === step ? "step" : undefined}
        className={`rounded-full px-3 py-1 text-xs font-semibold ${i === step ? "bg-navy-900 text-white" : i < step ? "bg-teal2-50 text-teal-800 ring-1 ring-teal-200" : "bg-slate-100 text-slate-500"}`}>
        {i + 1}. {s}</li>)}
    </ol>
    {formError ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{formError}</p> : null}
    <div className="space-y-4">
      {step === 0 && <>
        <Field label="Email address" error={errors.email}>{input("email", { type: "email", autoComplete: "email" })}</Field>
        <Field label="Password" error={errors.password} hint="At least 10 characters. Do not reuse a real password in this demo.">
          {input("password", { type: "password", autoComplete: "new-password" })}</Field>
        <Field label="Confirm password" error={errors.confirm}>{input("confirm", { type: "password", autoComplete: "new-password" })}</Field>
      </>}
      {step === 1 && <>
        <Field label="Full name" error={errors.full_name}>{input("full_name", { autoComplete: "name" })}</Field>
        <Field label="Date of birth" error={errors.date_of_birth}>{input("date_of_birth", { type: "date", autoComplete: "bday" })}</Field>
        <Field label="Phone (optional)" error={errors.phone}>{input("phone", { type: "tel", autoComplete: "tel" })}</Field>
      </>}
      {step === 2 && <>
        <Field label="Address line 1" error={errors.address_line1}>{input("address_line1", { autoComplete: "address-line1" })}</Field>
        <Field label="Town or city" error={errors.city}>{input("city", { autoComplete: "address-level2" })}</Field>
        <Field label="Postcode" error={errors.postcode}>{input("postcode", { autoComplete: "postal-code" })}</Field>
        <Field label="Country">{input("country", { autoComplete: "country-name" })}</Field>
      </>}
      {step === 3 && <>
        <dl className="space-y-1 rounded-lg bg-slate-50 p-4 text-sm ring-1 ring-slate-200">
          <div><dt className="inline font-medium">Name: </dt><dd className="inline">{f.full_name}</dd></div>
          <div><dt className="inline font-medium">Email: </dt><dd className="inline">{f.email}</dd></div>
          <div><dt className="inline font-medium">Address: </dt><dd className="inline">{f.address_line1}, {f.city}, {f.postcode}, {f.country}</dd></div>
        </dl>
        {([["consent_terms", "I accept the terms of use."], ["consent_privacy", "I have read the privacy notice."],
           ["marketing", "Optional: send me product news by email."]] as const).map(([k, label]) =>
          <div key={k}><label className="flex items-start gap-2 text-sm text-slate-700">
            <input type="checkbox" className="mt-0.5 h-4 w-4 rounded border-slate-300" checked={Boolean(f[k])}
              aria-invalid={!!errors[k]} onChange={(e) => set(k, e.target.checked)} />{label}</label>
            {errors[k] ? <p role="alert" className="mt-1 text-xs font-medium text-red-700">{errors[k]}</p> : null}</div>)}
      </>}
    </div>
    <div className="mt-6 flex gap-2">
      {step > 0 ? <button type="button" className="btn-secondary" onClick={() => setStep(step - 1)}>Back</button> : null}
      {step < 3
        ? <button type="button" className="btn-primary flex-1" onClick={() => { if (validate(step)) setStep(step + 1); }}>Continue</button>
        : <button type="submit" disabled={busy} className="btn-primary flex-1">{busy ? "Creating account..." : "Create account"}</button>}
    </div>
    <p className="mt-4 text-center text-sm text-slate-600">Already have an account?{" "}
      <Link href="/login" className="font-medium text-teal-800 underline-offset-2 hover:underline">Sign in</Link></p>
  </form>;
}
