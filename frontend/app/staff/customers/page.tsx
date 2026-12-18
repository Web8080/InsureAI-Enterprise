"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Customers" description="Customer records, contact details and account state. Handle personal data on a need-to-know basis; access is audited." tabs={[
    { label: "All customers", path: "/customers" },
    { label: "Messages", path: "/communications/messages", description: "Recent secure messages from customers." },
    { label: "Notifications", path: "/notifications" },
  ]} />;
}
