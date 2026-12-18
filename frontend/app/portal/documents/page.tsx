"use client";
import { PageHeader, RecordList } from "@/components/ui";
import { fmtDate, pick } from "@/lib/types";
export default function Page() {
  return <div>
    <PageHeader title="Documents" description="Policy schedules, claim evidence, letters and statements held on your account." />
    <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
      <RecordList path="/documents" emptyTitle="No documents" columns={[
        { key: "name", label: "Document", render: (r) => pick(r, ["name", "filename", "title", "id"]) },
        { key: "type", label: "Type", render: (r) => pick(r, ["document_type", "type", "category"]) },
        { key: "related", label: "Related to", render: (r) => pick(r, ["policy_number", "claim_number", "related_reference"], "-") },
        { key: "created_at", label: "Added", render: (r) => fmtDate(pick(r, ["created_at", "uploaded_at"])) },
      ]} />
    </div>
    <p className="mt-4 text-sm text-slate-500">Need a document in large print, audio or another format? Ask through Support and we will provide it.</p>
  </div>;
}
