import Link from "next/link";
import { CtaBand, FeatureGrid, Hero, PublicLayout, Section } from "@/components/public";

export const metadata = { title: "InsureAI Enterprise - Insurance, handled with care" };

const PRODUCTS: Array<[string, string]> = [
  ["Motor insurance", "Comprehensive, third party fire and theft, and third party cover with courtesy car options, windscreen cover and a clear excess you choose up front."],
  ["Home insurance", "Buildings and contents cover for owners and renters, with accidental damage options and a home emergency helpline when something goes wrong."],
  ["Travel insurance", "Single trip and annual multi-trip cover including medical expenses, cancellation and baggage, with cover for many pre-existing conditions assessed fairly."],
  ["Life and protection", "Term life, critical illness and income protection that pay out when your family needs it most, with honest questions and no hidden small print."],
  ["Pet insurance", "Vet fee cover with lifetime and time-limited options, dental cover and a 24 hour vet helpline for advice when you are worried."],
  ["Business insurance", "Public liability, professional indemnity and property cover for small businesses, tradespeople and landlords, scaled to how you actually work."],
];

export default function HomePage() {
  return <PublicLayout>
    <Hero eyebrow="InsureAI Enterprise"
      title="Insurance that explains itself, and people who decide"
      body="Buy and manage cover online, report a claim in minutes, and follow every step in your portal. Our AI prepares summaries and checks documents so our people can spend their time on your case. Every consequential decision is made by a human, and you can always ask why."
      primary={["/signup", "Get covered"]} secondary={["/claims", "How claims work"]} />

    <Section title="Cover for the things that matter" intro="Straightforward products, priced on your actual risk, with documents written in plain English.">
      <FeatureGrid items={PRODUCTS} />
      <p className="mt-6"><Link href="/insurance" className="font-semibold text-teal-800 underline underline-offset-4">Compare all insurance products</Link></p>
    </Section>

    <Section tone="slate" title="Making a claim, step by step" intro="A claim should not feel like a second accident. Here is exactly what happens after you report one.">
      <ol className="grid gap-5 md:grid-cols-3">
        {[
          ["1. Tell us what happened", "Use the guided claim form in your portal. It asks for the incident, the people and vehicles involved, and any evidence you have. You get a claim number straight away."],
          ["2. We review the evidence", "A claims handler reviews your documents and policy. AI helps by summarising documents and flagging anything missing, but the handler checks everything and asks you directly if more is needed."],
          ["3. A person decides", "Your handler assesses cover against your policy wording, explains the decision in writing, and arranges settlement or repair. You can track each stage and message us at any point."],
        ].map(([t, b]) => <li key={t} className="rounded-xl bg-white p-6 shadow-sm">
          <h3 className="font-semibold text-navy-900">{t}</h3><p className="mt-2 text-sm leading-relaxed text-slate-600">{b}</p></li>)}
      </ol>
      <div className="mt-6 flex flex-wrap gap-3">
        <Link href="/portal/claims/new" className="btn-primary">Report a claim</Link>
        <Link href="/claims" className="btn-secondary">Claims guidance</Link>
      </div>
    </Section>

    <Section title="Trust, security and accountable AI" intro="We run one insurer on one platform, so your data is never shared between competing companies. These are the controls that protect it.">
      <FeatureGrid items={[
        ["Humans make the decisions", "AI recommends and prepares. Underwriting, claims, settlement and risk decisions are approved by named staff, recorded in an audit trail you can request."],
        ["Evidence, not assertions", "AI analysis cites the documents it used, shows a confidence level, and flags when a human review is required. Uncited output is treated with caution."],
        ["Security by design", "Role-based access, multi-factor authentication, encrypted connections, prompt-injection and data-loss monitoring, and a tamper-evident audit log."],
        ["Fair risk signals", "Where our systems spot a potential anomaly, it is treated as a signal to check, never as proof. Language matters: we investigate, we do not accuse."],
        ["Your data, your rights", "Access, correct and export your information from your portal. We explain what we collect and why, in the privacy notice, in plain English."],
        ["Accessible by default", "Semantic pages, keyboard navigation, visible focus, labelled forms and contrast-checked colours across the public site and portal."],
      ]} />
      <p className="mt-6 flex flex-wrap gap-5">
        <Link href="/security" className="font-semibold text-teal-800 underline underline-offset-4">How we protect your data</Link>
        <Link href="/ai" className="font-semibold text-teal-800 underline underline-offset-4">How we use AI</Link>
      </p>
    </Section>

    <Section tone="slate" title="One platform, end to end" intro="Customer portal, claims, underwriting, payments, documents, analytics and governance share one record, so you never have to repeat yourself.">
      <FeatureGrid items={[
        ["Customer portal", "Policies, claims, payments, documents, messages and notifications in one secure place, on any device."],
        ["Staff operations", "Queues, workspaces and approvals that keep cases moving and service levels visible to managers."],
        ["Governed AI operations", "A register of every AI system, its risk assessment, evaluations, prompts, models and observability, reviewed by compliance."],
      ]} />
    </Section>
    <CtaBand />
  </PublicLayout>;
}
