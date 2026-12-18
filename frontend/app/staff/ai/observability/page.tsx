"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="AI observability" description="Latency, token use, cost, errors and drift across AI systems, so degradation is spotted and rolled back." tabs={[
    { label: "Summary", path: "/ai/observability/summary", kind: "summary", description: "Headline latency, token, cost and error figures from the API." },
    { label: "Runs", path: "/ai/runs", description: "Run-level detail behind the summary figures." },
    { label: "Evaluations and drift", path: "/ai/evaluations", description: "Scheduled evaluations used to detect quality drift over time." },
    { label: "Security events", path: "/security/events", description: "Prompt injection, tool abuse and data-loss signals affecting AI workflows." },
  ]} />;
}
