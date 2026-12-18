"use client";
import Link from "next/link";
import { Card, PageHeader } from "@/components/ui";
const TOPICS: Array<[string, string, string]> = [
  ["Track or update a claim", "See the current stage, timeline, documents and your next action.", "/portal/claims"],
  ["Report a new claim", "Guided first notification of loss with evidence upload.", "/portal/claims/new"],
  ["Policy documents", "Schedules, wording and letters held on your account.", "/portal/documents"],
  ["Payments and billing", "Premiums, instalments and settlement payments.", "/portal/payments"],
  ["Account security", "Multi-factor authentication, sessions and password help.", "/portal/security"],
  ["Message us securely", "Questions attached to your account record, answered by the right team.", "/portal/messages"],
  ["Complaints", "How decisions are reviewed and how to ask for a second look.", "/claims"],
  ["Accessibility", "Formats, adjustments and reporting a barrier.", "/accessibility"],
];
export default function Page() {
  return <div>
    <PageHeader title="Support" description="Help with your account, policies and claims. For emergencies, contact emergency services first." />
    <div className="grid gap-5 sm:grid-cols-2">
      {TOPICS.map(([t, b, href]) => <Card key={t} title={t}>
        <p className="text-sm text-slate-600">{b}</p>
        <Link href={href} className="btn-secondary mt-4 inline-block">Open</Link></Card>)}
    </div>
  </div>;
}
