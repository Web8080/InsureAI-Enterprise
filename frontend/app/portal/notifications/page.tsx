"use client";
import { PageHeader, RecordList, StatusBadge } from "@/components/ui";
import { fmtDate, pick } from "@/lib/types";
export default function Page() {
  return <div>
    <PageHeader title="Notifications" description="Updates about your policies, claims, payments and account security." />
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <RecordList path="/notifications" emptyTitle="No notifications" columns={[
        { key: "title", label: "Notification", render: (r) => pick(r, ["title", "subject", "message", "id"]) },
        { key: "type", label: "Type", render: (r) => pick(r, ["type", "category"], "-") },
        { key: "status", label: "State", render: (r) => <StatusBadge value={r.read_at || r.is_read ? "Read" : pick(r, ["status"], "Unread")} /> },
        { key: "created_at", label: "Received", render: (r) => fmtDate(pick(r, ["created_at", "sent_at"])) },
      ]} />
    </div>
  </div>;
}
