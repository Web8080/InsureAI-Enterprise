"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Finance" description="Payments, settlement queue and financial reports. Settlements require human approval before money moves." tabs={[
    { label: "Payments", path: "/payments" },
    { label: "Settlement queue", path: "/payments?status=pending", description: "Payments awaiting release. Verify payee details independently before approving." },
    { label: "Approvals", path: "/ai/approvals", description: "Human approvals that gate settlement and other consequential actions." },
    { label: "Reports", path: "/reports/summary", kind: "summary" },
  ]} />;
}
