import { AuthShell, SignupForm } from "@/components/auth";
export const metadata = { title: "Create account" };
export default function Page() { return <AuthShell title="Create your account" subtitle="Four short steps: account, personal information, address, and consent."><SignupForm /></AuthShell>; }
