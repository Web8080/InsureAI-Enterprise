import Link from "next/link";
import { PublicLayout, Section } from "@/components/public";
export const metadata = { title: "Page not found" };
export default function NotFound() {
  return <PublicLayout><Section title="Page not found"
    intro="That page does not exist or has moved. Check the address, or use one of these routes.">
    <div className="flex flex-wrap gap-2">
      <Link href="/" className="btn-primary">Home</Link>
      <Link href="/portal" className="btn-secondary">Customer portal</Link>
      <Link href="/staff" className="btn-secondary">Staff operations</Link>
      <Link href="/contact" className="btn-secondary">Contact</Link>
    </div></Section></PublicLayout>;
}
