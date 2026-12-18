"use client";
import React, { useState } from "react";
import Link from "next/link";
import { Logo } from "./shell";

const NAV: Array<[string, string]> = [
  ["/products", "Products"], ["/insurance", "Insurance"], ["/claims", "Claims"],
  ["/technology", "Technology"], ["/security", "Security"], ["/ai", "AI"],
  ["/about", "About"], ["/contact", "Contact"],
];

export function PublicLayout({ children }: { children: React.ReactNode }) {
  const [open, setOpen] = useState(false);
  return <div className="flex min-h-screen flex-col">
    <a href="#main" className="skip-link">Skip to main content</a>
    <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/95 backdrop-blur">
      <div className="mx-auto flex max-w-7xl flex-wrap items-center gap-4 px-4 py-3 sm:px-6">
        <Link href="/" aria-label="InsureAI Enterprise home"><Logo /></Link>
        <nav aria-label="Public" className="ml-2 hidden flex-1 items-center gap-1 lg:flex">
          {NAV.map(([href, label]) => <Link key={href} href={href}
            className="rounded-lg px-3 py-2 text-sm font-medium text-slate-700 hover:bg-slate-100 hover:text-navy-900">{label}</Link>)}
        </nav>
        <div className="ml-auto flex items-center gap-2">
          <Link href="/staff/login" className="hidden text-sm font-medium text-slate-600 underline-offset-2 hover:underline sm:inline">Staff sign in</Link>
          <Link href="/login" className="btn-secondary">Customer sign in</Link>
          <Link href="/signup" className="btn-primary">Get covered</Link>
          <button className="btn-secondary lg:hidden" aria-expanded={open} onClick={() => setOpen(!open)}>Menu</button>
        </div>
      </div>
      {open ? <nav aria-label="Public mobile" className="border-t border-slate-100 px-4 py-2 lg:hidden">
        {NAV.map(([href, label]) => <Link key={href} href={href} onClick={() => setOpen(false)}
          className="block rounded-lg px-3 py-2 text-sm font-medium text-slate-700 hover:bg-slate-100">{label}</Link>)}
        <Link href="/staff/login" className="block rounded-lg px-3 py-2 text-sm font-medium text-slate-700 hover:bg-slate-100">Staff sign in</Link>
      </nav> : null}
    </header>
    <main id="main" className="flex-1">{children}</main>
    <footer className="bg-navy-950 text-slate-300">
      <div className="mx-auto grid max-w-7xl gap-8 px-4 py-12 sm:px-6 md:grid-cols-4">
        <div><Logo dark />
          <p className="mt-3 text-sm text-slate-400">The enterprise operating system for a single insurer. AI recommends, humans decide.</p>
          <p className="mt-3 text-xs text-slate-500">Demonstration environment with synthetic data. Not a regulated insurer.</p></div>
        <nav aria-label="Products"><h2 className="mb-3 text-sm font-semibold text-white">Products</h2>
          <ul className="space-y-2 text-sm">
            <li><Link className="hover:text-white" href="/insurance">Insurance cover</Link></li>
            <li><Link className="hover:text-white" href="/claims">Making a claim</Link></li>
            <li><Link className="hover:text-white" href="/portal">Customer portal</Link></li>
            <li><Link className="hover:text-white" href="/products">Platform modules</Link></li></ul></nav>
        <nav aria-label="Company"><h2 className="mb-3 text-sm font-semibold text-white">Company</h2>
          <ul className="space-y-2 text-sm">
            <li><Link className="hover:text-white" href="/about">About</Link></li>
            <li><Link className="hover:text-white" href="/technology">Technology</Link></li>
            <li><Link className="hover:text-white" href="/ai">AI capability</Link></li>
            <li><Link className="hover:text-white" href="/contact">Contact</Link></li></ul></nav>
        <nav aria-label="Legal"><h2 className="mb-3 text-sm font-semibold text-white">Legal and trust</h2>
          <ul className="space-y-2 text-sm">
            <li><Link className="hover:text-white" href="/security">Security</Link></li>
            <li><Link className="hover:text-white" href="/privacy">Privacy</Link></li>
            <li><Link className="hover:text-white" href="/terms">Terms</Link></li>
            <li><Link className="hover:text-white" href="/accessibility">Accessibility</Link></li></ul></nav>
      </div>
      <div className="border-t border-navy-800 px-4 py-4 text-center text-xs text-slate-500">
        InsureAI Enterprise. Synthetic demonstration data only. Cover is subject to terms, conditions and underwriting.
      </div>
    </footer>
  </div>;
}

export function Hero({ eyebrow, title, body, primary, secondary }: {
  eyebrow: string; title: string; body: string;
  primary?: [string, string]; secondary?: [string, string];
}) {
  return <section className="bg-navy-900 text-white">
    <div className="mx-auto max-w-7xl px-4 py-16 sm:px-6 lg:py-20">
      <p className="text-sm font-semibold uppercase tracking-widest text-teal-300">{eyebrow}</p>
      <h1 className="mt-3 max-w-3xl text-4xl font-bold tracking-tight sm:text-5xl">{title}</h1>
      <p className="mt-4 max-w-2xl text-lg text-slate-300">{body}</p>
      <div className="mt-8 flex flex-wrap gap-3">
        {primary ? <Link href={primary[0]} className="btn-primary px-6 py-3 text-base">{primary[1]}</Link> : null}
        {secondary ? <Link href={secondary[0]} className="inline-flex items-center rounded-lg border border-slate-400 px-6 py-3 text-base font-semibold text-white hover:bg-navy-800">{secondary[1]}</Link> : null}
      </div>
    </div></section>;
}

export function Section({ title, intro, children, tone = "white" }: {
  title: string; intro?: string; children: React.ReactNode; tone?: "white" | "slate";
}) {
  return <section className={tone === "slate" ? "bg-slate-50" : "bg-white"}>
    <div className="mx-auto max-w-7xl px-4 py-14 sm:px-6">
      <h2 className="text-3xl font-bold tracking-tight text-navy-900">{title}</h2>
      {intro ? <p className="mt-2 max-w-3xl text-slate-600">{intro}</p> : null}
      <div className="mt-8">{children}</div>
    </div></section>;
}

export function FeatureGrid({ items }: { items: Array<[string, string]> }) {
  return <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
    {items.map(([title, body]) => <article key={title} className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
      <h3 className="font-semibold text-navy-900">{title}</h3>
      <p className="mt-2 text-sm leading-relaxed text-slate-600">{body}</p></article>)}
  </div>;
}

export function CtaBand() {
  return <section className="bg-teal-800 text-white">
    <div className="mx-auto flex max-w-7xl flex-wrap items-center justify-between gap-4 px-4 py-12 sm:px-6">
      <div><h2 className="text-2xl font-bold">Ready to get covered, or need to make a claim?</h2>
        <p className="mt-1 text-teal-100">Create an account in minutes, or sign in to report and track a claim.</p></div>
      <div className="flex gap-3">
        <Link href="/signup" className="rounded-lg bg-white px-5 py-3 font-semibold text-teal-900 hover:bg-teal-50">Create account</Link>
        <Link href="/portal/claims/new" className="rounded-lg border border-white px-5 py-3 font-semibold text-white hover:bg-teal-700">Report a claim</Link>
      </div></div></section>;
}

export function ProsePage({ eyebrow, title, intro, sections }: {
  eyebrow: string; title: string; intro: string; sections: Array<[string, string[]]>;
}) {
  return <PublicLayout>
    <Hero eyebrow={eyebrow} title={title} body={intro} />
    <section className="mx-auto max-w-3xl px-4 py-14 sm:px-6">
      {sections.map(([heading, paragraphs]) => <div key={heading} className="mb-10">
        <h2 className="text-2xl font-bold text-navy-900">{heading}</h2>
        {paragraphs.map((p, i) => <p key={i} className="mt-3 leading-relaxed text-slate-700">{p}</p>)}
      </div>)}
    </section>
    <CtaBand />
  </PublicLayout>;
}
