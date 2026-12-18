"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Analytics" description="Claims, underwriting, customer, risk and AI analytics from the warehouse. Figures come from the analytics API, never from the browser." tabs={[
    { label: "Claims", path: "/analytics/claims", kind: "chart" },
    { label: "Underwriting", path: "/analytics/underwriting", kind: "chart" },
    { label: "Customers", path: "/analytics/customers", kind: "chart" },
    { label: "Fraud and risk", path: "/analytics/fraud", kind: "chart", description: "Potential anomaly volumes and investigation outcomes. Signals are probabilistic." },
    { label: "AI", path: "/ai/observability/summary", kind: "summary" },
    { label: "Snowflake explorer", render: () => <div className="max-w-3xl space-y-3 text-sm leading-relaxed text-slate-700"><p>{"Warehouse layers: raw landing tables mirror source systems unchanged; staging applies typing, deduplication and conformed keys; curated models hold governed business entities such as policy, claim and customer; marts serve each analytics domain. Access is role-based, sensitive columns are masked outside privileged roles, and every mart documents its lineage and freshness. Pipeline and quality state for these layers is on the Data platform page."}</p><p>Configuration changes in this area are versioned, evaluated where they affect AI behaviour, and written to the audit trail. No figures are shown here because this section is configuration, not reporting.</p></div> },
  ]} />;
}
