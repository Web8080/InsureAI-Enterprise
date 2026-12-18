import Link from "next/link";
import { AuthShell } from "@/components/auth";
export const metadata = { title: "Account locked" };
export default function Page() {
  return <AuthShell title="Account locked" subtitle="Too many failed sign-in attempts, or a security hold on this account.">
    <div className="space-y-4 text-sm text-slate-700">
      <p>For your protection, sign-in is paused. Wait a short time and try again, reset your password, or contact us if you did not make those attempts.</p>
      <p>Staff will never ask for your password or one-time code to unlock an account.</p>
      <div className="flex flex-wrap gap-2">
        <Link href="/forgot-password" className="btn-primary">Reset password</Link>
        <Link href="/contact" className="btn-secondary">Contact support</Link>
        <Link href="/login" className="btn-secondary">Back to sign in</Link>
      </div>
    </div>
  </AuthShell>;
}
