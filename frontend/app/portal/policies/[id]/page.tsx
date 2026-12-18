"use client";
import Link from "next/link";
import { ApiGate, Card, KeyValueGrid, PageHeader, RecordList, useApi } from "@/components/ui";
import { extractRecord, pick } from "@/lib/types";

export default function Page({ params }: { params: { id: string } }) {
  const state = useApi(`/policies/${encodeURIComponent(params.id)}`);
  return <div>
    <PageHeader title="Policy details" description="Cover summary, key dates and amounts from your policy record."
      action={<div className="flex gap-2"><Link href="/portal/policies" className="btn-secondary">All policies</Link>
        <Link href="/portal/claims/new" className="btn-primary">Report a claim</Link></div>} />
    <ApiGate state={state}>{(data) => {
      const rec = extractRecord(data);
      return <div className="space-y-6">
        <Card title={pick(rec, ["policy_number", "reference"], `Policy ${params.id}`)}><KeyValueGrid record={rec} /></Card>
        <Card title="Policy documents">
          <RecordList path={`/documents?policy_id=${encodeURIComponent(params.id)}`} emptyTitle="No policy documents" />
        </Card>
      </div>;
    }}</ApiGate>
  </div>;
}
