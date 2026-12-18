"use client";
import { ReviewWorkspace } from "@/components/review";
export default function Page() {
  return <ReviewWorkspace title="Underwriting"
    description="Applications awaiting assessment. AI analysis summarises risk factors and recommends terms; an underwriter makes and records the decision."
    listPath="/underwriting/applications" subjectType="underwriting_application"
    emptyTitle="No applications"
    caution="Declines and loadings must be explainable to the applicant. Record the specific factors behind your decision in the decision note." />;
}
