"use client";
import Link from "next/link";
import { PageHeader, RecordList, StatusBadge } from "@/components/ui";
import { fmtDate, pick } from "@/lib/types";

export default function Page() {
  return <div>
    <PageHeader title="My claims" description="Track each claim through Submitted, Initial Review, Evidence Review, Assessment, Decision and Settlement."
      action={<Link href="/portal/claims/new" className="btn-primary">Report a claim</Link>} />
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <RecordList path="/claims" emptyTitle="No claims"
        rowHref={(r) => r.id !== undefined ? `/portal/claims/${r.id}` : null}
        columns={[
          { key: "claim_number", label: "Claim", render: (r) => pick(r, ["claim_number", "reference", "id"]) },
          { key: "type", label: "Type", render: (r) => pick(r, ["claim_type", "type", "incident_type"]) },
          { key: "status", label: "Status", render: (r) => <StatusBadge value={pick(r, ["status", "stage"], "Unknown")} /> },
          { key: "incident_date", label: "Incident date", render: (r) => fmtDate(pick(r, ["incident_date", "date_of_loss", "created_at"])) },
          { key: "next_action", label: "Next action", render: (r) => pick(r, ["next_action", "next_step"], "We will update you here") },
          { key: "updated_at", label: "Updated", render: (r) => fmtDate(pick(r, ["updated_at", "created_at"])) },
        ]} />
    </div></div>;
}
