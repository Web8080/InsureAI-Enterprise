"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Documents" description="Policy schedules, claim evidence, letters and generated documents across the operation." tabs={[
    { label: "All documents", path: "/documents" },
    { label: "Claim evidence", path: "/documents?type=evidence", description: "Evidence uploaded against claims. Verify provenance before relying on a document." },
    { label: "Audit of document access", path: "/audit/events", description: "Document access and generation events from the audit trail." },
  ]} />;
}
