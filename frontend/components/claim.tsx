"use client";
import React from "react";

export const CLAIM_STAGES = ["Submitted", "Initial Review", "Evidence Review", "Assessment", "Decision", "Settlement"];

export function stageIndex(status: string): number {
  const s = status.toLowerCase().replace(/[_-]+/g, " ");
  if (/(settled|settlement|paid|closed|complete)/.test(s)) return 5;
  if (/(decision|approved|declined|rejected|offer)/.test(s)) return 4;
  if (/(assess|valuation|quantum)/.test(s)) return 3;
  if (/(evidence|document)/.test(s)) return 2;
  if (/(initial|triage|review|progress|open|pending)/.test(s)) return 1;
  return 0;
}

export function ClaimTracker({ status }: { status: string }) {
  const current = stageIndex(status);
  return <ol aria-label={`Claim progress: ${CLAIM_STAGES[current]}`} className="grid gap-2 sm:grid-cols-3 lg:grid-cols-6">
    {CLAIM_STAGES.map((stage, i) => <li key={stage} aria-current={i === current ? "step" : undefined}
      className={`rounded-lg border p-3 text-center text-sm ${i < current ? "border-teal-200 bg-teal2-50 text-teal-900"
        : i === current ? "border-navy-900 bg-navy-900 font-semibold text-white" : "border-slate-200 bg-white text-slate-500"}`}>
      <span aria-hidden className="block text-xs">{i < current ? "Done" : i === current ? "Current stage" : "To come"}</span>{stage}</li>)}
  </ol>;
}
