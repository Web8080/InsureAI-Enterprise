"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Reports" description="Operational, regulatory and management reports generated from governed data." tabs={[
    { label: "Summary", path: "/reports/summary", kind: "summary" },
    { label: "Claims analytics", path: "/analytics/claims", kind: "chart" },
    { label: "Underwriting analytics", path: "/analytics/underwriting", kind: "chart" },
    { label: "AI observability", path: "/ai/observability/summary", kind: "summary" },
    { label: "Audit extract", path: "/audit/events" },
  ]} />;
}
