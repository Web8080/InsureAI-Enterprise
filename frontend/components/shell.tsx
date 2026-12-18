"use client";
import React, { useEffect, useState } from "react";
import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import { apiFetch, clearSession, getAccessToken, getStoredUser } from "@/lib/api";
import { extractList, pick, str, type User } from "@/lib/types";

interface NavItem { href: string; label: string; roles?: string[]; }
const ALL_STAFF = ["admin", "executive", "claims", "underwriter", "fraud", "compliance", "security", "governance", "service", "finance", "data", "staff", "manager"];
export const STAFF_NAV: NavItem[] = [
  { href: "/staff", label: "Dashboard" },
  { href: "/staff/claims", label: "Claims", roles: ["claims", "fraud", "service", "compliance", "executive", "admin"] },
  { href: "/staff/approvals", label: "Approvals", roles: ["claims", "underwriter", "fraud", "compliance", "governance", "executive", "admin", "finance"] },
  { href: "/staff/underwriting", label: "Underwriting", roles: ["underwriter", "compliance", "executive", "admin"] },
  { href: "/staff/fraud", label: "Fraud and risk", roles: ["fraud", "claims", "compliance", "security", "executive", "admin"] },
  { href: "/staff/customers", label: "Customers", roles: ["service", "claims", "underwriter", "executive", "admin"] },
  { href: "/staff/policies", label: "Policies", roles: ["underwriter", "service", "claims", "finance", "executive", "admin"] },
  { href: "/staff/documents", label: "Documents" },
  { href: "/staff/tasks", label: "Tasks" },
  { href: "/staff/communications", label: "Communications", roles: ["service", "claims", "compliance", "executive", "admin"] },
  { href: "/staff/service", label: "Customer service", roles: ["service", "claims", "executive", "admin"] },
  { href: "/staff/ai", label: "AI operations", roles: ["governance", "data", "security", "compliance", "executive", "admin"] },
  { href: "/staff/ai/observability", label: "AI observability", roles: ["governance", "data", "security", "executive", "admin"] },
  { href: "/staff/governance", label: "AI governance", roles: ["governance", "compliance", "security", "executive", "admin"] },
  { href: "/staff/security", label: "Security", roles: ["security", "compliance", "governance", "executive", "admin"] },
  { href: "/staff/audit", label: "Audit", roles: ["compliance", "security", "governance", "executive", "admin", "fraud"] },
  { href: "/staff/data", label: "Data platform", roles: ["data", "governance", "executive", "admin"] },
  { href: "/staff/analytics", label: "Analytics", roles: ["data", "executive", "finance", "underwriter", "claims", "fraud", "admin"] },
  { href: "/staff/finance", label: "Finance", roles: ["finance", "executive", "admin", "claims"] },
  { href: "/staff/reports", label: "Reports" },
  { href: "/staff/admin", label: "Administration", roles: ["admin", "security", "executive"] },
];
export const PORTAL_NAV: NavItem[] = [
  { href: "/portal", label: "Dashboard" },
  { href: "/portal/policies", label: "My policies" },
  { href: "/portal/claims", label: "My claims" },
  { href: "/portal/claims/new", label: "Report a claim" },
  { href: "/portal/payments", label: "Payments" },
  { href: "/portal/documents", label: "Documents" },
  { href: "/portal/messages", label: "Messages" },
  { href: "/portal/notifications", label: "Notifications" },
  { href: "/portal/profile", label: "Profile" },
  { href: "/portal/security", label: "Security" },
  { href: "/portal/support", label: "Support" },
];

function roleVisible(item: NavItem, role: string): boolean {
  if (!item.roles) return true;
  if (!role) return true; // unknown role shape: show, API still enforces access
  const r = role.toLowerCase();
  if (r.includes("admin") || r.includes("executive")) return true;
  return item.roles.some((x) => r.includes(x));
}

export function Logo({ dark = false }: { dark?: boolean }) {
  return <span className="inline-flex items-center gap-2">
    <span aria-hidden className="flex h-9 w-9 items-center justify-center rounded-lg bg-teal-700 font-bold text-white">I</span>
    <span className={`text-lg font-bold tracking-tight ${dark ? "text-white" : "text-navy-900"}`}>InsureAI<span className="text-teal-600"> Enterprise</span></span>
  </span>;
}

export function AppShell({ variant, children }: { variant: "staff" | "portal"; children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();
  const [user, setUser] = useState<User | null>(null);
  const [ready, setReady] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<Array<Record<string, unknown>> | null>(null);
  const [searchError, setSearchError] = useState("");
  const loginPath = variant === "staff" ? "/staff/login" : "/login";

  useEffect(() => {
    const token = getAccessToken();
    if (!token) { router.replace(`${loginPath}?next=${encodeURIComponent(pathname || "")}`); return; }
    setUser(getStoredUser());
    setReady(true);
    apiFetch("/auth/me").then((me) => {
      const u = (me && typeof me === "object" && "user" in (me as object)
        ? (me as { user: User }).user : me) as User;
      if (u && typeof u === "object") setUser(u);
    }).catch(() => { /* keep stored user; page-level calls surface errors */ });
  }, [loginPath, pathname, router]);

  const nav = (variant === "staff" ? STAFF_NAV : PORTAL_NAV).filter((i) => roleVisible(i, str(user?.role, "")));
  const displayName = str(user?.full_name ?? user?.name ?? user?.email, variant === "staff" ? "Staff member" : "Customer");

  async function runSearch(e: React.FormEvent) {
    e.preventDefault();
    if (!query.trim()) return;
    setSearchError(""); setResults(null);
    try {
      const data = await apiFetch(`/search?q=${encodeURIComponent(query.trim())}`);
      setResults(extractList(data));
    } catch (err) {
      setSearchError(err instanceof Error ? err.message : "Search failed.");
    }
  }
  function signOut() { clearSession(); router.replace(loginPath); }

  if (!ready) {
    return <div className="flex min-h-screen items-center justify-center bg-slate-50 p-6">
      <div className="max-w-sm text-center">
        <Logo />
        <p role="status" className="mt-4 text-sm text-slate-600">Checking your session. If you are not signed in you will be taken to the sign-in page.</p>
        <Link href={loginPath} className="btn-primary mt-4 inline-block">Go to sign in</Link>
      </div></div>;
  }

  const sidebar = <nav aria-label={variant === "staff" ? "Staff operations" : "Customer portal"} className="flex h-full flex-col">
    <div className="px-5 py-5"><Link href={variant === "staff" ? "/staff" : "/portal"} aria-label="InsureAI Enterprise home"><Logo dark /></Link>
      <p className="mt-1 text-xs text-slate-300">{variant === "staff" ? "Staff operations" : "Customer portal"}</p></div>
    <ul className="flex-1 space-y-0.5 overflow-y-auto px-3 pb-4">
      {nav.map((item) => {
        const active = pathname === item.href || (item.href !== "/staff" && item.href !== "/portal" && pathname?.startsWith(`${item.href}/`));
        return <li key={item.href}><Link href={item.href} aria-current={active ? "page" : undefined}
          className={`block rounded-lg px-3 py-2 text-sm font-medium focus:outline-none focus:ring-2 focus:ring-teal-400 ${active ? "bg-teal-700 text-white" : "text-slate-200 hover:bg-navy-800 hover:text-white"}`}>{item.label}</Link></li>;
      })}
    </ul>
    <div className="border-t border-navy-800 px-5 py-4 text-xs text-slate-300">
      <p>AI recommends, humans decide.</p>
      <Link href="/" className="mt-1 inline-block underline underline-offset-2 hover:text-white">Public website</Link>
    </div></nav>;

  return <div className="min-h-screen bg-slate-50 lg:flex">
    <a href="#main" className="skip-link">Skip to main content</a>
    <aside className="hidden w-64 shrink-0 bg-navy-900 lg:sticky lg:top-0 lg:block lg:h-screen">{sidebar}</aside>
    {menuOpen ? <div className="fixed inset-0 z-40 bg-navy-950/60 lg:hidden" role="dialog" aria-modal="true" aria-label="Navigation menu">
      <div className="h-full w-72 bg-navy-900">{sidebar}</div>
      <button aria-label="Close menu" onClick={() => setMenuOpen(false)} className="absolute right-4 top-4 rounded-lg bg-white px-3 py-2 text-sm font-medium">Close</button>
    </div> : null}
    <div className="min-w-0 flex-1">
      <header className="sticky top-0 z-30 border-b border-slate-200 bg-white/95 backdrop-blur">
        <div className="flex flex-wrap items-center gap-3 px-4 py-3 sm:px-6">
          <button className="btn-secondary lg:hidden" onClick={() => setMenuOpen(true)} aria-expanded={menuOpen}>Menu</button>
          <form onSubmit={runSearch} role="search" className="flex min-w-[200px] flex-1 items-center gap-2">
            <label htmlFor="global-search" className="sr-only">Search customers, policies and claims</label>
            <input id="global-search" type="search" value={query} onChange={(e) => setQuery(e.target.value)}
              placeholder="Search customers, policies, claims..." className="input max-w-md" />
            <button type="submit" className="btn-secondary">Search</button>
          </form>
          <Link href={variant === "staff" ? "/staff/tasks" : "/portal/notifications"} className="text-sm font-medium text-teal-800 underline-offset-2 hover:underline">
            {variant === "staff" ? "My tasks" : "Notifications"}</Link>
          <div className="text-right">
            <p className="text-sm font-semibold text-navy-900">{displayName}</p>
            <p className="text-xs capitalize text-slate-500">{str(user?.role, variant === "staff" ? "Staff" : "Customer")}</p>
          </div>
          <button onClick={signOut} className="btn-secondary">Sign out</button>
        </div>
        {searchError ? <p role="alert" className="border-t border-red-100 bg-red-50 px-6 py-2 text-sm text-red-800">{searchError}</p> : null}
        {results !== null ? <div className="max-h-72 overflow-y-auto border-t border-slate-100 px-6 py-3">
          <div className="mb-2 flex items-center justify-between"><p className="text-sm font-semibold">Search results ({results.length})</p>
            <button className="text-sm text-teal-800 underline" onClick={() => setResults(null)}>Clear</button></div>
          {!results.length ? <p className="text-sm text-slate-500">No matching records.</p> :
            <ul className="divide-y divide-slate-100">{results.slice(0, 20).map((r, i) =>
              <li key={str(r.id ?? i)} className="py-2 text-sm text-slate-700">
                <span className="font-medium">{pick(r, ["title", "name", "full_name", "reference", "claim_number", "policy_number", "email"], "Record")}</span>
                <span className="text-slate-500"> {pick(r, ["type", "status", "email"], "") !== "-" ? `- ${pick(r, ["type", "status", "email"])}` : ""}</span>
              </li>)}</ul>}
        </div> : null}
      </header>
      <main id="main" className="mx-auto max-w-[1400px] px-4 py-6 sm:px-6">{children}</main>
      <footer className="border-t border-slate-200 px-6 py-4 text-xs text-slate-500">
        InsureAI Enterprise. Synthetic demonstration environment. Do not enter real personal data.
      </footer>
    </div>
  </div>;
}
export { ALL_STAFF };
