"use client";
import { ReviewWorkspace } from "@/components/review";
export default function Page() {
  return <ReviewWorkspace title="Fraud and risk investigation"
    description="Potential anomaly alerts, risk signals and related entities for investigation. Signals are probabilistic and must be corroborated before any action affecting a customer."
    listPath="/fraud/alerts" subjectType="fraud_alert"
    emptyTitle="No risk alerts"
    caution="Language matters: these are potential anomalies, not findings of fraud. Never accuse a customer on the basis of a signal alone; investigate, document, and escalate through approvals." />;
}
