"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="AI governance" description="AI inventory, risk assessments, controls, incidents and approvals. Every AI system has an owner and a review cadence." tabs={[
    { label: "AI inventory", path: "/governance/ai-systems", description: "Every registered AI system, its purpose, owner and risk tier." },
    { label: "Risk assessments", path: "/governance/ai-systems", description: "Risk tier and assessment state per system. High-risk systems require documented controls and human oversight." },
    { label: "Controls", render: () => <div className="max-w-3xl space-y-3 text-sm leading-relaxed text-slate-700"><p>{"Controls include human approval for consequential actions, citation and confidence display, prompt-injection and data-loss monitoring, least-privilege tool access, evaluation gates before release, and full audit logging. Control effectiveness is reviewed against incidents and evaluation results."}</p><p>Configuration changes in this area are versioned, evaluated where they affect AI behaviour, and written to the audit trail. No figures are shown here because this section is configuration, not reporting.</p></div> },
    { label: "Incidents", path: "/security/events", description: "AI-related security and safety incidents requiring review." },
    { label: "Approvals", path: "/ai/approvals", description: "Human decisions on AI recommendations, the core governance control in daily operation." },
    { label: "Audit", path: "/audit/events" },
  ]} />;
}
