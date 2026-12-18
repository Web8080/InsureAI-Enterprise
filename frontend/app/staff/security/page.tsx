"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Security" description="Security events, prompt injection, tool abuse, data-loss prevention and access logs." tabs={[
    { label: "Security events", path: "/security/events" },
    { label: "Prompt injection", path: "/security/events?type=prompt_injection", description: "Attempts to manipulate AI behaviour through crafted input. Blocked attempts are logged with the source workflow." },
    { label: "Tool abuse", path: "/security/events?type=tool_abuse", description: "Agent tool calls outside permitted scope, denied and recorded." },
    { label: "DLP", path: "/security/events?type=dlp", description: "Data-loss prevention checks on AI outputs and outbound messages." },
    { label: "Access logs", path: "/audit/events", description: "Who accessed what, from the tamper-evident audit trail." },
    { label: "Users and roles", path: "/admin/users" },
  ]} />;
}
