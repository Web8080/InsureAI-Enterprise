"use client";
import { PageHeader, RecordList, StatusBadge } from "@/components/ui";
import { fmtDate, fmtMoney, pick } from "@/lib/types";
export default function Page() {
  return <div>
    <PageHeader title="Payments" description="Premiums, instalments and settlement payments on your account." />
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <RecordList path="/payments" emptyTitle="No payments" columns={[
        { key: "reference", label: "Reference", render: (r) => pick(r, ["reference", "id"]) },
        { key: "type", label: "Type", render: (r) => pick(r, ["type", "payment_type", "description"]) },
        { key: "amount", label: "Amount", render: (r) => fmtMoney(r.amount) },
        { key: "status", label: "Status", render: (r) => <StatusBadge value={pick(r, ["status"], "Unknown")} /> },
        { key: "due_date", label: "Due", render: (r) => fmtDate(pick(r, ["due_date", "scheduled_date", "created_at"])) },
        { key: "paid_at", label: "Paid", render: (r) => fmtDate(pick(r, ["paid_at", "completed_at"], "-")) },
      ]} />
    </div>
    <p className="mt-4 text-sm text-slate-500">If a payment looks wrong, message us from the Messages page so it is attached to your account record. Never pay anyone who contacts you unexpectedly asking for bank transfer.</p>
  </div>;
}
