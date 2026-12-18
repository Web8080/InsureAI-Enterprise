"use client";
import Link from "next/link";
import { PageHeader, RecordList, StatusBadge } from "@/components/ui";
import { fmtDate, fmtMoney, pick } from "@/lib/types";

export default function Page() {
  return <div>
    <PageHeader title="My policies" description="Your cover, renewal dates, premiums and excesses. Select a policy for documents and full details."
      action={<Link href="/insurance" className="btn-secondary">Explore cover</Link>} />
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <RecordList path="/policies" emptyTitle="No policies"
        rowHref={(r) => r.id !== undefined ? `/portal/policies/${r.id}` : null}
        columns={[
          { key: "policy_number", label: "Policy", render: (r) => pick(r, ["policy_number", "reference", "id"]) },
          { key: "product", label: "Product", render: (r) => pick(r, ["product", "product_name", "type", "cover_type"]) },
          { key: "status", label: "Status", render: (r) => <StatusBadge value={pick(r, ["status"], "Unknown")} /> },
          { key: "start_date", label: "Starts", render: (r) => fmtDate(pick(r, ["start_date", "inception_date", "created_at"])) },
          { key: "end_date", label: "Renews / ends", render: (r) => fmtDate(pick(r, ["end_date", "renewal_date", "expiry_date"])) },
          { key: "premium", label: "Premium", render: (r) => fmtMoney(r.premium ?? r.annual_premium ?? r.monthly_premium) },
          { key: "excess", label: "Excess", render: (r) => fmtMoney(r.excess ?? r.voluntary_excess) },
        ]} />
    </div></div>;
}
