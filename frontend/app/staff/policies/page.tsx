"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Policies" description="All policies across products, with status, premium and renewal visibility for service, underwriting and finance." tabs={[
    { label: "All policies", path: "/policies", description: "Live policy records from the API. Search by policy number, customer or product." },
    { label: "Underwriting applications", path: "/underwriting/applications", description: "Applications that will become policies once an underwriter approves terms." },
    { label: "Payments", path: "/payments", description: "Premium collection state across the book." },
  ]} />;
}
