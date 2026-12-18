import Link from "next/link";
import { AuthShell } from "@/components/auth";
export const metadata = { title: "Access denied" };
export default function Page() {
  return <AuthShell title="Access denied" subtitle="Your account does not include access to that area.">
    <div className="space-y-4 text-sm text-slate-700">
      <p>Access is role-based and enforced by the API on every request. If you believe your role is wrong, ask your administrator to review it; the request and decision will be recorded in the audit trail.</p>
      <div className="flex flex-wrap gap-2">
        <Link href="/portal" className="btn-primary">Go to customer portal</Link>
        <Link href="/staff" className="btn-secondary">Go to staff operations</Link>
        <Link href="/" className="btn-secondary">Public website</Link>
      </div>
    </div>
  </AuthShell>;
}
