"use client";
import React, { useState } from "react";
import Link from "next/link";
import { Hero, PublicLayout, Section } from "@/components/public";
import { Field } from "@/components/ui";

export default function ContactPage() {
  const [form, setForm] = useState({ name: "", email: "", topic: "General enquiry", message: "" });
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [sent, setSent] = useState(false);
  function submit(e: React.FormEvent) {
    e.preventDefault();
    const errs: Record<string, string> = {};
    if (!form.name.trim()) errs.name = "Enter your name.";
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(form.email)) errs.email = "Enter a valid email address.";
    if (form.message.trim().length < 10) errs.message = "Tell us a little more (at least 10 characters).";
    setErrors(errs);
    if (!Object.keys(errs).length) setSent(true);
  }
  return <PublicLayout>
    <Hero eyebrow="Contact" title="Talk to a person" body="For account-specific matters, secure messages in your portal land directly on your file. For everything else, use the form or the details below." />
    <Section title="Contact options">
      <div className="grid gap-8 lg:grid-cols-2">
        <div className="space-y-5">
          {[
            ["Existing customers", "Sign in and use Messages, so your question is attached to your policy or claim."],
            ["Claims emergency", "If someone is injured or your home is uninhabitable, call the 24 hour claims line shown in your policy documents first, then report in the portal."],
            ["Accessibility and formats", "Ask for documents in large print, audio or another format through the form or your portal."],
            ["Complaints", "Tell us what went wrong and what you would like us to do. A handler not involved in the original decision reviews complaints."],
          ].map(([t, b]) => <article key={t} className="rounded-xl border border-slate-200 p-5">
            <h3 className="font-semibold text-navy-900">{t}</h3><p className="mt-1 text-sm text-slate-600">{b}</p></article>)}
          <p><Link href="/login" className="btn-primary">Sign in to message us securely</Link></p>
        </div>
        <div className="rounded-xl border border-slate-200 p-6 shadow-sm">
          <h3 className="text-lg font-semibold text-navy-900">Send an enquiry</h3>
          {sent ? <div role="status" className="mt-4 rounded-lg bg-emerald-50 p-4 text-sm text-emerald-900 ring-1 ring-emerald-200">
            <p className="font-semibold">Thank you, {form.name.split(" ")[0]}.</p>
            <p className="mt-1">Your enquiry about &quot;{form.topic}&quot; has been recorded in this demonstration. In a live deployment it would be routed to the right team with a reference number emailed to {form.email}. For anything account-specific, please use secure portal messages.</p>
            <button className="btn-secondary mt-3" onClick={() => setSent(false)}>Send another</button></div>
          : <form onSubmit={submit} noValidate className="mt-4 space-y-4">
            <Field label="Full name" error={errors.name}>
              <input className="input" autoComplete="name" value={form.name} aria-invalid={!!errors.name}
                onChange={(e) => setForm({ ...form, name: e.target.value })} /></Field>
            <Field label="Email address" error={errors.email}>
              <input className="input" type="email" autoComplete="email" value={form.email} aria-invalid={!!errors.email}
                onChange={(e) => setForm({ ...form, email: e.target.value })} /></Field>
            <Field label="Topic">
              <select className="input" value={form.topic} onChange={(e) => setForm({ ...form, topic: e.target.value })}>
                {["General enquiry", "New quote", "Existing policy", "Claim", "Complaint", "Accessibility", "Press and partnerships"].map((t) => <option key={t}>{t}</option>)}
              </select></Field>
            <Field label="Message" error={errors.message}>
              <textarea className="input" rows={5} value={form.message} aria-invalid={!!errors.message}
                onChange={(e) => setForm({ ...form, message: e.target.value })} /></Field>
            <button type="submit" className="btn-primary w-full">Send enquiry</button>
            <p className="text-xs text-slate-500">Demonstration environment: do not include real personal or financial data.</p>
          </form>}
        </div>
      </div>
    </Section>
  </PublicLayout>;
}
