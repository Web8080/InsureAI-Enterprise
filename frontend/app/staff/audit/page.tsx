"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Audit" description="Search the tamper-evident audit trail. Every consequential action records who, what, when and the hash link to the previous event." tabs={[
    { label: "Events", path: "/audit/events", description: "Search by actor, action or entity. Select a claim workspace to see its filtered trail." },
    { label: "Hash chain", render: () => <div className="max-w-3xl space-y-3 text-sm leading-relaxed text-slate-700"><p>{"Each audit event carries a hash of its contents plus the hash of the previous event, forming a chain. Altering or deleting a historical event breaks every subsequent hash, which verification detects. Chain verification runs on a schedule and failures raise a security incident."}</p><p>Configuration changes in this area are versioned, evaluated where they affect AI behaviour, and written to the audit trail. No figures are shown here because this section is configuration, not reporting.</p></div> },
    { label: "Security events", path: "/security/events" },
    { label: "AI decisions", path: "/ai/approvals", description: "Human decisions on AI recommendations, with notes and identity." },
  ]} />;
}
