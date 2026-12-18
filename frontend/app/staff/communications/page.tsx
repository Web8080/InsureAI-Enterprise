"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Communications" description="Customer messages, notifications and outbound correspondence. AI-drafted letters require human approval before sending." tabs={[
    { label: "Messages", path: "/communications/messages" },
    { label: "Notifications", path: "/notifications" },
    { label: "Approvals for outbound drafts", path: "/ai/approvals" },
  ]} />;
}
