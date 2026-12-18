"use client";
import { ModulePage } from "@/components/module";
export default function Page() {
  return <ModulePage title="Data platform" description="Pipelines, quality, lineage, catalogue and freshness for operational and warehouse data." tabs={[
    { label: "Pipelines", path: "/data/pipelines", description: "Ingestion and transformation pipelines with run state and schedule." },
    { label: "Quality", path: "/data/quality", description: "Data quality checks: completeness, validity, uniqueness and reconciliation results." },
    { label: "Lineage", render: () => <div className="max-w-3xl space-y-3 text-sm leading-relaxed text-slate-700"><p>{"Lineage traces each curated table back through staging to its operational source, including the transformations applied. It is used for impact analysis before schema changes and for answering where a figure came from."}</p><p>Configuration changes in this area are versioned, evaluated where they affect AI behaviour, and written to the audit trail. No figures are shown here because this section is configuration, not reporting.</p></div> },
    { label: "Catalogue", path: "/data/pipelines", description: "Catalogued datasets are the pipeline outputs with owners, descriptions and sensitivity classification." },
    { label: "Freshness", path: "/data/quality", description: "Freshness checks alert when a dataset misses its expected update window." },
  ]} />;
}
