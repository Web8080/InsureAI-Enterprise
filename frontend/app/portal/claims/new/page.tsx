"use client";
import React, { useState } from "react";
import Link from "next/link";
import { Card, Field, PageHeader, useApi } from "@/components/ui";
import { apiFetch } from "@/lib/api";
import { extractList, extractRecord, pick, str } from "@/lib/types";

const STEPS = ["Policy", "Incident", "Description", "People and property", "Evidence", "Review and submit"];
const INCIDENT_TYPES = ["Motor accident", "Theft", "Fire", "Escape of water", "Storm damage", "Accidental damage",
  "Travel disruption", "Medical", "Pet illness or injury", "Liability", "Other"];

export default function Page() {
  const policies = useApi("/policies");
  const [step, setStep] = useState(0);
  const [busy, setBusy] = useState(false);
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [formError, setFormError] = useState("");
  const [files, setFiles] = useState<File[]>([]);
  const [result, setResult] = useState<{ id?: string; claim_number?: string } | null>(null);
  const [f, setF] = useState({ policy_id: "", incident_type: "", incident_date: "", incident_time: "",
    location: "", description: "", police_reference: "", injuries: "no", people: "", vehicles: "", assets: "",
    estimated_amount: "", contact_preference: "portal message" });
  const set = (k: string, v: string) => setF((p) => ({ ...p, [k]: v }));
  const policyRows = extractList(policies.data);

  function validate(s: number): boolean {
    const errs: Record<string, string> = {};
    if (s === 0 && !f.policy_id && policyRows.length) errs.policy_id = "Select the policy this claim is against.";
    if (s === 1) {
      if (!f.incident_type) errs.incident_type = "Select the incident type.";
      if (!f.incident_date) errs.incident_date = "Enter the date it happened.";
      else if (new Date(f.incident_date) > new Date()) errs.incident_date = "Incident date cannot be in the future.";
      if (!f.location.trim()) errs.location = "Enter where it happened.";
    }
    if (s === 2 && f.description.trim().length < 20) errs.description = "Describe what happened in at least 20 characters. Facts only is fine.";
    if (s === 3 && f.estimated_amount && Number(f.estimated_amount) < 0) errs.estimated_amount = "Estimated amount cannot be negative.";
    setErrors(errs);
    return !Object.keys(errs).length;
  }

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setBusy(true); setFormError("");
    try {
      const body: Record<string, unknown> = {
        policy_id: f.policy_id || undefined,
        claim_type: f.incident_type, incident_type: f.incident_type,
        incident_date: f.incident_date, incident_time: f.incident_time || undefined,
        location: f.location, description: f.description,
        police_reference: f.police_reference || undefined,
        injuries_reported: f.injuries === "yes",
        people_involved: f.people || undefined, vehicles_involved: f.vehicles || undefined,
        assets_involved: f.assets || undefined,
        estimated_amount: f.estimated_amount ? Number(f.estimated_amount) : undefined,
        contact_preference: f.contact_preference,
      };
      const created = extractRecord(await apiFetch("/claims", { method: "POST", body }));
      const claimId = str(created.id, "");
      // Evidence upload is best-effort after creation; failures are reported, not hidden.
      const failed: string[] = [];
      if (claimId && claimId !== "-") {
        for (const file of files) {
          try { const fd = new FormData(); fd.append("file", file);
            await apiFetch(`/claims/${encodeURIComponent(claimId)}/documents`, { method: "POST", formData: fd });
          } catch { failed.push(file.name); }
        }
      }
      setResult({ id: claimId !== "-" ? claimId : undefined,
        claim_number: pick(created, ["claim_number", "reference"], claimId !== "-" ? claimId : "see My claims") });
      if (failed.length) setFormError(`Claim created, but these files did not upload: ${failed.join(", ")}. Add them from the claim page.`);
    } catch (err) { setFormError(err instanceof Error ? err.message : "Claim submission failed."); }
    finally { setBusy(false); }
  }

  if (result) return <div>
    <PageHeader title="Claim submitted" description="Your claim is now with our team at the Submitted stage." />
    <Card>
      <p className="text-sm text-slate-600">Your claim number is</p>
      <p className="mt-1 text-3xl font-bold text-navy-900">{result.claim_number}</p>
      <p className="mt-3 max-w-2xl text-sm text-slate-600">Keep this number for every conversation. A handler will complete the initial review, check your evidence and message you in the portal if anything else is needed. AI may help summarise your documents, but a person makes every decision.</p>
      {formError ? <p role="alert" className="mt-3 rounded-lg bg-amber-50 p-3 text-sm text-amber-900 ring-1 ring-amber-200">{formError}</p> : null}
      <div className="mt-5 flex flex-wrap gap-2">
        {result.id ? <Link href={`/portal/claims/${result.id}`} className="btn-primary">Track this claim</Link> : null}
        <Link href="/portal/claims" className="btn-secondary">My claims</Link>
        <Link href="/portal" className="btn-secondary">Dashboard</Link>
      </div>
    </Card></div>;

  const input = (k: keyof typeof f, props: React.InputHTMLAttributes<HTMLInputElement> = {}) =>
    <input className="input" value={f[k]} aria-invalid={!!errors[k]} {...props} onChange={(e) => set(k, e.target.value)} />;

  return <div>
    <PageHeader title="Report a claim" description="First notification of loss. Six short steps. If anyone is injured or in danger, contact emergency services first." />
    <ol aria-label="Claim form progress" className="mb-6 flex flex-wrap gap-2">
      {STEPS.map((s, i) => <li key={s} aria-current={i === step ? "step" : undefined}
        className={`rounded-full px-3 py-1 text-xs font-semibold ${i === step ? "bg-navy-900 text-white" : i < step ? "bg-teal2-50 text-teal-800 ring-1 ring-teal-200" : "bg-slate-100 text-slate-500"}`}>{i + 1}. {s}</li>)}
    </ol>
    <Card>
      <form onSubmit={submit} noValidate>
        {formError ? <p role="alert" className="mb-4 rounded-lg bg-red-50 p-3 text-sm text-red-800 ring-1 ring-red-200">{formError}</p> : null}
        <div className="grid gap-4 sm:grid-cols-2">
          {step === 0 && <div className="sm:col-span-2 space-y-3">
            <Field label="Which policy is this claim against?" error={errors.policy_id}>
              <select className="input" value={f.policy_id} aria-invalid={!!errors.policy_id} onChange={(e) => set("policy_id", e.target.value)}>
                <option value="">{policies.loading ? "Loading your policies..." : "Select a policy"}</option>
                {policyRows.map((p) => <option key={str(p.id)} value={str(p.id)}>
                  {pick(p, ["policy_number", "reference", "id"])} - {pick(p, ["product", "product_name", "type"], "Policy")} ({pick(p, ["status"], "status unknown")})</option>)}
              </select></Field>
            {policies.error ? <p role="alert" className="rounded-lg bg-amber-50 p-3 text-sm text-amber-900 ring-1 ring-amber-200">
              Your policies could not be loaded ({policies.error.message}). You can continue and a handler will match the claim to your policy, or retry.</p> : null}
            {!policies.loading && !policies.error && !policyRows.length
              ? <p className="text-sm text-slate-600">No policies were returned for your account. Continue and a handler will match the claim, or check My policies first.</p> : null}
          </div>}
          {step === 1 && <>
            <Field label="Incident type" error={errors.incident_type}>
              <select className="input" value={f.incident_type} aria-invalid={!!errors.incident_type} onChange={(e) => set("incident_type", e.target.value)}>
                <option value="">Select incident type</option>{INCIDENT_TYPES.map((t) => <option key={t}>{t}</option>)}</select></Field>
            <Field label="Date it happened" error={errors.incident_date}>{input("incident_date", { type: "date" })}</Field>
            <Field label="Time (if known)">{input("incident_time", { type: "time" })}</Field>
            <Field label="Location" error={errors.location}>{input("location", { placeholder: "Town, road, or property address" })}</Field>
            <Field label="Police reference (if reported)">{input("police_reference")}</Field>
            <Field label="Was anyone injured?">
              <select className="input" value={f.injuries} onChange={(e) => set("injuries", e.target.value)}>
                <option value="no">No</option><option value="yes">Yes</option><option value="unknown">Not sure</option></select></Field>
          </>}
          {step === 2 && <div className="sm:col-span-2">
            <Field label="What happened?" error={errors.description} hint="Facts in your own words: what happened, in what order, and what was damaged or lost.">
              <textarea className="input" rows={7} value={f.description} aria-invalid={!!errors.description}
                onChange={(e) => set("description", e.target.value)} /></Field>
          </div>}
          {step === 3 && <>
            <Field label="People involved" hint="Names and contact details of anyone else involved, and witnesses.">
              <textarea className="input" rows={3} value={f.people} onChange={(e) => set("people", e.target.value)} /></Field>
            <Field label="Vehicles involved" hint="Registrations, make and model, and insurer if known.">
              <textarea className="input" rows={3} value={f.vehicles} onChange={(e) => set("vehicles", e.target.value)} /></Field>
            <Field label="Property or assets involved" hint="Items damaged, stolen or lost, with approximate age and value.">
              <textarea className="input" rows={3} value={f.assets} onChange={(e) => set("assets", e.target.value)} /></Field>
            <Field label="Estimated amount (GBP, if known)" error={errors.estimated_amount}>
              {input("estimated_amount", { type: "number", min: "0", step: "0.01", inputMode: "decimal" })}</Field>
          </>}
          {step === 4 && <div className="sm:col-span-2 space-y-3">
            <Field label="Evidence files" hint="Photos, reports, receipts. You can also add evidence later from the claim page.">
              <input type="file" multiple className="input" aria-label="Evidence files"
                onChange={(e) => setFiles(Array.from(e.target.files || []))} /></Field>
            {files.length ? <ul className="list-disc pl-5 text-sm text-slate-700">
              {files.map((file) => <li key={file.name}>{file.name} ({Math.max(1, Math.round(file.size / 1024))} KB)</li>)}</ul>
              : <p className="text-sm text-slate-500">No files selected. That is fine; you can upload evidence after submitting.</p>}
          </div>}
          {step === 5 && <div className="sm:col-span-2 space-y-4">
            <dl className="grid gap-x-6 gap-y-2 rounded-lg bg-slate-50 p-4 text-sm ring-1 ring-slate-200 sm:grid-cols-2">
              {[["Policy", f.policy_id || "To be matched by handler"], ["Incident type", f.incident_type],
                ["Date", f.incident_date], ["Time", f.incident_time || "Not given"], ["Location", f.location],
                ["Injuries", f.injuries], ["Police reference", f.police_reference || "None"],
                ["Estimated amount", f.estimated_amount ? `GBP ${f.estimated_amount}` : "Not given"],
                ["Evidence files", files.length ? files.map((x) => x.name).join(", ") : "None yet"]]
                .map(([k, v]) => <div key={k}><dt className="inline font-medium text-slate-700">{k}: </dt><dd className="inline text-slate-600">{v}</dd></div>)}
              <div className="sm:col-span-2"><dt className="font-medium text-slate-700">Description</dt>
                <dd className="mt-0.5 whitespace-pre-wrap text-slate-600">{f.description}</dd></div>
            </dl>
            <Field label="How should we contact you about this claim?">
              <select className="input" value={f.contact_preference} onChange={(e) => set("contact_preference", e.target.value)}>
                <option>portal message</option><option>email</option><option>phone</option></select></Field>
            <p className="text-sm text-slate-600">By submitting, you confirm this information is accurate to the best of your knowledge. A handler reviews every claim; AI assistance is used only to prepare and summarise.</p>
          </div>}
        </div>
        <div className="mt-6 flex gap-2">
          {step > 0 ? <button type="button" className="btn-secondary" onClick={() => setStep(step - 1)}>Back</button> : null}
          {step < STEPS.length - 1
            ? <button type="button" className="btn-primary flex-1 sm:flex-none sm:px-8"
                onClick={() => { if (validate(step)) setStep(step + 1); }}>Continue</button>
            : <button type="submit" disabled={busy} className="btn-primary flex-1 sm:flex-none sm:px-8">
                {busy ? "Submitting..." : "Submit claim"}</button>}
        </div>
      </form>
    </Card>
  </div>;
}
