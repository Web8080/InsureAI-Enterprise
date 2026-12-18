"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Tasks" description="Assigned work, SLA deadlines and follow-ups across teams." tabs={[
    { label: "My tasks", path: "/tasks" },
    { label: "Notifications", path: "/notifications" },
    { label: "Approvals waiting", path: "/ai/approvals", description: "Human decisions that may be blocking case progress." },
  ]} />;
}
